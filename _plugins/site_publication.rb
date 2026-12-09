# Site-owned release boundary and presentation corrections. No gem templates are shadowed.
require 'nokogiri'
require 'digest'
require 'json'
require 'uri'
require 'base64'
module SitePublication
  PAGES = %w[_pages/about.md _pages/biography.md _pages/publications.md _pages/investigative-research.md _pages/essays.md _pages/manifesto.md _pages/essays-no-exemption.html _pages/intelligence-osint.md _pages/cv.md _pages/404.md _pages/licensing.md _pages/publications-feed.xml robots.txt].freeze
  SOURCE_FILES = PAGES + %w[CNAME LICENSE-CODE.md LICENSE-CONTENT.md THIRD-PARTY-NOTICES.md _data/production.json _data/local_assets.json _data/publication_catalog.json Gemfile Gemfile.lock .gitignore LICENSE _config.yml README.md _plugins/site_publication.rb _layouts/research.liquid _layouts/research_article.liquid _layouts/manifesto_text.liquid _layouts/research_cv.liquid _layouts/publication_record.liquid _includes/site/article-card.liquid _includes/site/approved-document.liquid _includes/site/research-index.liquid _includes/site/publication-record.liquid _data/cv.yml _data/documents.yml _data/socials.yml _data/research_sections.json _data/publication_allowlist.json _data/article_cards.json _data/illustrations.json assets/identity/research.css assets/identity/preferences.js assets/identity/mohnish-illustration.webp assets/identity/professional_portrait_cutout.webp _data/identity_assets.json assets/research/migration.css assets/research/presentation.css bin/build-site.py bin/check-publication-documents.rb .github/workflows/pages.yml]
  def self.stop(message)
    raise Jekyll::Errors::FatalException, "Publication gate: #{message}"
  end
  def self.slugify(text)
    s = text.to_s.downcase.gsub(/[^a-z0-9]+/, '-').gsub(/\A-+|-+\z/, '')
    s.empty? ? 'section' : s
  end
  def self.gate(site)
    mode = site.config['publication_mode']
    stop('unknown build mode') unless %w[local_review production].include?(mode)
    stop('production environment requires a release-only production build') if Jekyll.env == 'production' && mode != 'production'
    site.collections.fetch('research').docs.each do |d|
      meta = (site.data['article_cards'] || {})[d.data['permalink']] || {}
      if meta['catalog_hidden']
        d.data['catalog_hidden'] = true
        d.data['title'] += ' — earlier local HTML v4' unless d.data['title'].end_with?(' — earlier local HTML v4')
      end
      sort_date = meta['sort_date'].to_s.strip
      title_key = d.data['title'].to_s.downcase
      d.data['sort_key'] = if sort_date.match?(/\A\d{4}-\d{2}-\d{2}\z/)
                             '0-' + sort_date.tr('0123456789', '9876543210') + '-' + title_key
                           else
                             '1-' + title_key
                           end
      d.data['description'] = meta['summary'] if meta['summary'] && !meta['summary'].to_s.strip.empty?
    end
    return unless mode == 'production'
    stop('release stage must remain local_candidate') unless site.config['release_stage'] == 'local_candidate'
    stop('public deployment is not authorized') unless site.config['public_deployment_authorized'] == false
    origin = URI.parse(site.config['url'].to_s)
    stop('HTTPS production origin required') unless origin.scheme == 'https' && origin.host && !%w[localhost 127.0.0.1].include?(origin.host)
    test = site.config['reserved_test_origin'] == true
    selected = site.data.fetch('production')
    stop('origin/base path differs from owner-selected production identity') unless test || (site.config['url'] == selected['origin'] && site.config['baseurl'].to_s == selected['baseurl'])
    stop('CNAME differs from selected production host') unless File.read(File.join(site.source, 'CNAME')).strip == URI.parse(selected['origin']).host
    stop('reserved test origin cannot deploy in Actions') if test && ENV['GITHUB_ACTIONS'] == 'true'
    stop('reserved origin needs explicit test mode') if origin.host.end_with?('.invalid') && !test
    manifest_path = File.join(site.source, '_release_manifest.json')
    stop('assembled release manifest missing') unless File.file?(manifest_path)
    manifest = JSON.parse(File.read(manifest_path))
    found = Dir.glob(File.join(site.source, '**', '*'), File::FNM_DOTMATCH).select { |f| File.file?(f) }.map { |f| f.delete_prefix(site.source + '/') }.reject { |n| n == '_release_manifest.json' || n.split('/').any? { |p| %w[.git .bundle vendor _site .jekyll-cache].include?(p) } || n == '.jekyll-metadata' }
    stop('unexpected release source file') unless found.sort == manifest.keys.sort
    manifest.each do |n, sha|
      f = File.join(site.source, n)
      stop("changed or symlinked release file: #{n}") if File.symlink?(f) || Digest::SHA256.file(f).hexdigest != sha
    end
    allow = site.data['publication_allowlist']
    stop('allowlist must be a list') unless allow.is_a?(Array)
    approvals = {}
    allow.each do |a|
      stop('explicit owner local-candidate authorization missing') unless a['local_candidate_approved'] == true && !a['owner_approval_record'].to_s.strip.empty?
      stop('duplicate approved route') if approvals.key?(a['article_url'])
      approvals[a['article_url']] = a
    end
    docs = site.collections.fetch('research').docs
    docs.each do |d|
      a = approvals[d.data['permalink']]
      stop("unapproved article: #{d.relative_path}") unless a && Digest::SHA256.file(d.path).hexdigest == a['source_sha256']
    end
    routes = docs.map { |d| d.data['permalink'] }
    stop('approval registry does not match release documents') unless routes.sort == approvals.keys.sort
    cards = site.data['article_cards'] || {}
    stop('unapproved card metadata') unless (cards.keys - routes).empty?
    approved_assets = allow.flat_map { |a| a.fetch('assets', []) }
    asset_paths = approved_assets.map { |a| a['path'] }
    approved_assets.each do |a|
      path = a['path'].to_s
      stop('invalid associated asset path') unless path.start_with?('assets/research/') && !path.split('/').include?('..')
      stop('associated asset hash mismatch') unless File.file?(File.join(site.source, path)) && Digest::SHA256.file(File.join(site.source, path)).hexdigest == a['sha256']
    end
    local_assets = site.data.fetch('local_assets').fetch('resources')
    local_assets.each do |a|
      path = a['path'].to_s
      stop('invalid local resource path') unless path.start_with?('assets/third-party/') && !path.split('/').include?('..')
      stop('local resource hash mismatch') unless File.file?(File.join(site.source, path)) && Digest::SHA256.file(File.join(site.source, path)).hexdigest == a['sha256']
    end
    document_paths = []
    documents = site.data['documents']
    stop('document registry must be a list') unless documents.is_a?(Array)
    documents.each do |d|
      path = d['path'].to_s
      stop('document lacks local review authorization') unless d['local_candidate_approved'] == true && d['safety_reviewed'] == true && d['metadata_reviewed'] == true && (d['publication_approved'] == false || (d['publication_approved'] == true && !d['owner_publication_approval_record'].to_s.strip.empty?)) && !d['approval_record'].to_s.strip.empty?
      stop('invalid document path or relation') unless path.match?(%r{\A/assets/documents/[a-z0-9][a-z0-9.-]*\.pdf\z}) && routes.include?(d['article_url'])
      stop('duplicate document path') if document_paths.include?(path.delete_prefix('/'))
      f = File.join(site.source, path.delete_prefix('/'))
      stop('document hash/header mismatch') unless File.file?(f) && !File.symlink?(f) && Digest::SHA256.file(f).hexdigest == d['sha256'] && File.binread(f,5) == '%PDF-'
      document_paths << path.delete_prefix('/')
    end
    catalog = site.data['publication_catalog'] || {}
    keys = docs.map { |d| d.data['publication_key'] }.compact
    stop('unapproved publication catalog metadata') unless catalog.keys.sort == keys.sort
    docs.select { |d| d.data['publication_key'] }.each do |d|
      record = catalog[d.data['publication_key']]
      stop('publication PDF record mismatch') unless documents.any? { |x| x['article_url'] == d.data['permalink'] && x['sha256'] == record['source_sha256'] }
    end
    known = SOURCE_FILES + document_paths + local_assets.map { |a| a['path'] } + docs.map { |d| d.relative_path.delete_prefix('/') } + asset_paths
    stop('source outside minimal release allowlist') unless (found - known).empty?
    illustration_names = (site.data['illustrations'] || {}).keys
    stop('unapproved illustration metadata') unless (illustration_names - asset_paths.map { |n| File.basename(n) }).empty?
    site.pages.each do |p|
      relative = p.relative_path.delete_prefix('/')
      core_stylesheet = relative == 'assets/css/main.scss' && !File.file?(File.join(site.source, relative))
      stop("unexpected source page: #{p.relative_path}") unless PAGES.include?(relative) || core_stylesheet
    end
  end

  def self.add_meta(html, head, attr_key, attr_val, content)
    return if content.to_s.strip.empty?
    n = Nokogiri::XML::Node.new('meta', html)
    n[attr_key] = attr_val
    n['content'] = content.to_s
    head.add_child(n)
  end

  def self.present(site)
    review = site.config['publication_mode'] == 'local_review'
    base_prefix = site.config['baseurl'].to_s
    site_origin = site.config['url'].to_s
    docs_by_route = {}
    (site.data['documents'] || []).each do |d|
      if d['local_candidate_approved'] == true && d['safety_reviewed'] == true && d['metadata_reviewed'] == true && !d['approval_record'].to_s.strip.empty?
        docs_by_route[d['article_url']] = d
      end
    end

    all = site.pages + site.collections.values.flat_map(&:docs)
    all.each do |page|
      next unless page.output_ext == '.html'
      html = Nokogiri::HTML(page.output)
      head = html.at_css('head')
      body = html.at_css('body')
      next unless head && body

      # 1. Relocate site-owned stylesheets and preferences.js from body into head to avoid FOUC and invalid body <link>.
      body.css('link[rel="stylesheet"]').each do |lnk|
        href = lnk['href'].to_s
        head.add_child(lnk) if href.include?('/assets/identity/') || href.include?('/assets/research/')
      end
      body.css('script[src*="assets/identity/preferences.js"]').each { |scr| head.add_child(scr) }

      # 2. Accessible skip link and main landmark id, plus clickable MS homepage monogram.
      main_el = body.at_css('[role="main"]')
      if main_el
        main_el['id'] = 'main-content' if main_el['id'].to_s.empty?
        unless body.at_css('a.skip-link')
          skip = Nokogiri::XML::Node.new('a', html)
          skip['class'] = 'skip-link'
          skip['href'] = '#main-content'
          skip.content = 'Skip to main content'
          body.children.first ? body.children.first.add_previous_sibling(skip) : body.add_child(skip)
        end
      end
      nav_container = body.at_css('#navbar > .container')
      if nav_container
        nav_container.css('.navbar-brand').remove
        unless nav_container.at_css('a.navbar-monogram')
          mono = Nokogiri::XML::Node.new('a', html)
          mono['class'] = 'navbar-monogram'
          mono['href'] = base_prefix + '/'
          mono['aria-label'] = 'Mohnish Shende — Home'
          mono.content = 'MS'
          nav_container.children.first ? nav_container.children.first.add_previous_sibling(mono) : nav_container.add_child(mono)
        end
      end

      if review
        head.at_css('meta[name="robots"]')&.remove
        add_meta(html, head, 'name', 'robots', 'noindex, nofollow')
      end

      is_research = page.respond_to?(:collection) && page.collection.label == 'research'
      meta = is_research ? ((site.data['article_cards'] || {})[page.data['permalink']] || {}) : {}
      paper = (is_research && page.data['publication_key']) ? (site.data['publication_catalog'] || {})[page.data['publication_key']] : nil

      if is_research
        head.css('meta[name="author"]').remove
        if meta['authors'].is_a?(Array) && !meta['authors'].empty?
          add_meta(html, head, 'name', 'author', meta['authors'].join(', '))
        end
        if meta['summary'] && (n = head.at_css('meta[name="description"]'))
          n['content'] = meta['summary']
        end
        if meta['topics'].is_a?(Array) && !meta['topics'].empty? && (kn = head.at_css('meta[name="keywords"]'))
          kw = ((paper && paper['keywords']) || meta['topics']).uniq
          kn['content'] = kw.join(', ')
        end
        if meta['presentation_status'] && (n = html.at_css('.article-meta span'))
          n.content = meta['presentation_status']
        end
        area = html.at_css('.article-content')
        if area
          area.traverse do |n|
            n.content = n.text.gsub(/\\\[(Editorial omission:[^\]]*)\\\]/, '[\1]') if n.text?
          end
          hs = area.css('h1,h2,h3,h4,h5,h6')
          seen_top = false
          hs.each do |h|
            old = h.name[1].to_i
            seen_top = true if old == 1
            level = old == 1 ? 2 : [old + (seen_top ? 1 : 0), 6].min
            h['class'] = [h['class'], "source-heading-#{old}"].compact.join(' ')
            h.name = "h#{level}"
          end

          # Ensure deterministic heading IDs and build collapsible TOC for long-form articles (4+ h2 sections).
          used_ids = {}
          html.css('[id]').each { |el| used_ids[el['id']] = true }
          area.css('h2,h3').each do |h|
            next unless h['id'].to_s.empty?
            base_id = 'toc-' + slugify(h.text)
            candidate = base_id
            idx = 2
            while used_ids[candidate]
              candidate = "#{base_id}-#{idx}"
              idx += 1
            end
            h['id'] = candidate
            used_ids[candidate] = true
          end
          h2s = area.css('h2')
          if page.data['layout'] != 'publication_record' && page.data['toc'] != false && h2s.size >= 4 && !html.at_css('.article-toc')
            toc_nav = Nokogiri::XML::Node.new('nav', html)
            toc_nav['class'] = 'article-toc'
            toc_nav['aria-label'] = 'Table of contents'
            details = Nokogiri::XML::Node.new('details', html)
            details['open'] = 'open' if h2s.size <= 10
            summary = Nokogiri::XML::Node.new('summary', html)
            summary.content = 'Contents'
            ol = Nokogiri::XML::Node.new('ol', html)
            h2s.each do |h2|
              li = Nokogiri::XML::Node.new('li', html)
              a = Nokogiri::XML::Node.new('a', html)
              a['href'] = "##{h2['id']}"
              a.content = h2.text.strip
              li.add_child(a)
              ol.add_child(li)
            end
            details.add_child(summary)
            details.add_child(ol)
            toc_nav.add_child(details)
            h2s.first.add_previous_sibling(toc_nav)
          end

          area.css('[href],[src]').each do |n|
            %w[href src].each { |key| n[key] = base_prefix + n[key].delete_prefix('/al-folio') if n[key]&.start_with?('/al-folio/') }
          end
          area.css('img').each do |img|
            name = File.basename(URI.parse(img['src']).path)
            info = (site.data['illustrations'] || {})[name]
            next unless info
            img['alt'] = info['alt']
            if info['description']
              id = 'description-' + File.basename(name, '.*')
              n = Nokogiri::XML::Node.new('span', html); n['id'] = id; n['class'] = 'image-description'; n.content = info['description']; img.add_next_sibling(n); img['aria-describedby'] = id
            end
          end
        end
      end

      # 3. Canonical URL, Open Graph, Scholarly citation_* tags, and Schema.org JSON-LD.
      clean_path = page.url.to_s.sub(/index\.html\z/, '')
      canonical_url = site_origin + base_prefix + clean_path
      if page.url != '/404.html'
        page_title = page.data['title'].to_s
        desc_node = head.at_css('meta[name="description"]')
        page_desc = (meta['summary'] || (desc_node && desc_node['content']) || site.config['description']).to_s.gsub(/\s+/, ' ').strip
        og_title = (clean_path == '/' || page_title.empty?) ? site.config['title'].to_s : "#{page_title} | #{site.config['title']}"
        add_meta(html, head, 'property', 'og:site_name', site.config['title'])
        add_meta(html, head, 'property', 'og:type', is_research ? 'article' : 'website')
        add_meta(html, head, 'property', 'og:title', og_title)
        add_meta(html, head, 'property', 'og:description', page_desc)
        add_meta(html, head, 'property', 'og:url', canonical_url)
        add_meta(html, head, 'property', 'og:locale', site.config['lang'] || 'en')
        add_meta(html, head, 'name', 'twitter:card', 'summary')
        add_meta(html, head, 'name', 'twitter:title', og_title)
        add_meta(html, head, 'name', 'twitter:description', page_desc)

        if paper
          add_meta(html, head, 'name', 'citation_title', paper['title'])
          paper['authors'].to_a.each { |author| add_meta(html, head, 'name', 'citation_author', author) }
          add_meta(html, head, 'name', 'citation_doi', paper['doi']) if paper['doi']
          add_meta(html, head, 'name', 'citation_pdf_url', site_origin + base_prefix + paper['pdf_path']) if paper['pdf_path']
          pub_date = paper['publication_date'] || (paper['indexed_ssrn_dates'] && paper['indexed_ssrn_dates']['posted']) || (paper['registered_year'] && paper['registered_year'].to_s)
          add_meta(html, head, 'name', 'citation_publication_date', paper['publication_date']) if paper['publication_date']
          add_meta(html, head, 'name', 'citation_online_date', pub_date) if pub_date && !paper['publication_date']
          if paper['journal']
            add_meta(html, head, 'name', 'citation_journal_title', paper['journal'])
            add_meta(html, head, 'name', 'citation_volume', paper['volume']) if paper['volume']
            add_meta(html, head, 'name', 'citation_issue', paper['issue']) if paper['issue']
            if paper['journal_pages'].to_s.include?('-')
              fp, lp = paper['journal_pages'].to_s.split('-', 2)
              add_meta(html, head, 'name', 'citation_firstpage', fp)
              add_meta(html, head, 'name', 'citation_lastpage', lp)
            end
          end
          add_meta(html, head, 'name', 'citation_keywords', paper['keywords'].join('; ')) if paper['keywords'].is_a?(Array) && !paper['keywords'].empty?
          add_meta(html, head, 'name', 'citation_abstract_html_url', canonical_url)
        elsif is_research
          doc_rec = docs_by_route[page.data['permalink']]
          if doc_rec || page.data['section_label'] == 'Publications'
            add_meta(html, head, 'name', 'citation_title', page_title)
            (meta['authors'] || ['Mohnish Shende']).each { |author| add_meta(html, head, 'name', 'citation_author', author) }
            add_meta(html, head, 'name', 'citation_publication_date', meta['sort_date']) if meta['sort_date'].to_s.match?(/\A\d{4}-\d{2}-\d{2}\z/)
            add_meta(html, head, 'name', 'citation_pdf_url', site_origin + base_prefix + doc_rec['path']) if doc_rec
            add_meta(html, head, 'name', 'citation_abstract_html_url', canonical_url)
          end
        end

        # Schema.org JSON-LD (strictly verified metadata only)
        schema = nil
        if is_research
          is_scholarly = !paper.nil? || page.data['section_label'] == 'Publications'
          authors_list = ((paper && paper['authors']) || meta['authors'] || ['Mohnish Shende']).map do |a_name|
            person = { '@type' => 'Person', 'name' => a_name }
            if a_name.include?('Mohnish') && ((paper && paper['orcid']) || true)
              orcid = (paper && paper['orcid']) || '0009-0000-9466-3056'
              person['identifier'] = "https://orcid.org/#{orcid}"
              person['sameAs'] = ["https://orcid.org/#{orcid}"]
            end
            person
          end
          schema = {
            '@context' => 'https://schema.org',
            '@type' => is_scholarly ? 'ScholarlyArticle' : 'Article',
            'headline' => (paper && paper['title']) || page_title,
            'author' => authors_list.size == 1 ? authors_list.first : authors_list,
            'url' => canonical_url,
            'inLanguage' => site.config['lang'] || 'en'
          }
          schema['description'] = page_desc unless page_desc.empty?
          verified_date = (paper && paper['publication_date']) || (meta['sort_date'].to_s.match?(/\A\d{4}-\d{2}-\d{2}\z/) && meta['sort_date'] != '2026-01-01' ? meta['sort_date'] : nil) || (paper && paper['registered_year'] ? paper['registered_year'].to_s : nil) || (meta['citation_year'] && meta['citation_year'] != 'n.d.' ? meta['citation_year'].to_s : nil)
          schema['datePublished'] = verified_date if verified_date
          doi_val = (paper && paper['doi']) || meta['doi']
          if doi_val
            schema['identifier'] = { '@type' => 'PropertyValue', 'propertyID' => 'DOI', 'value' => doi_val }
            schema['sameAs'] = ["https://doi.org/#{doi_val}"]
          end
          if paper && paper['journal']
            periodical = { '@type' => 'Periodical', 'name' => paper['journal'] }
            schema['isPartOf'] = periodical
            schema['pageStart'], schema['pageEnd'] = paper['journal_pages'].split('-', 2) if paper['journal_pages'].to_s.include?('-')
          end
          kws = ((paper && paper['keywords']) || meta['topics'] || []).uniq
          schema['keywords'] = kws unless kws.empty?
          schema['license'] = paper['license_url'] if paper && paper['license_url']
          doc_rec = docs_by_route[page.data['permalink']]
          if doc_rec
            schema['encoding'] = {
              '@type' => 'MediaObject',
              'contentUrl' => site_origin + base_prefix + doc_rec['path'],
              'encodingFormat' => 'application/pdf'
            }
          end
        elsif clean_path == '/' || clean_path == '/about/'
          schema = {
            '@context' => 'https://schema.org',
            '@type' => 'ProfilePage',
            'url' => canonical_url,
            'mainEntity' => {
              '@type' => 'Person',
              'name' => 'Mohnish Shende',
              'jobTitle' => 'Multidisciplinary Researcher',
              'url' => site_origin + base_prefix + '/',
              'sameAs' => ['https://orcid.org/0009-0000-9466-3056']
            }
          }
        end
        if schema
          ld = Nokogiri::XML::Node.new('script', html)
          ld['type'] = 'application/ld+json'
          ld.content = JSON.generate(schema)
          head.add_child(ld)
        end
      end

      n = Nokogiri::XML::Node.new('link', html)
      n['rel'] = 'alternate'
      n['type'] = 'application/rss+xml'
      n['title'] = 'Publications'
      n['href'] = base_prefix + '/publications.xml'
      head.add_child(n)

      # 4. Localize exact pinned resources; no gem-owned runtime is changed.
      assets = site.data.fetch('local_assets')
      html.css('link[href],script[src]').each do |node_el|
        key = node_el.name == 'script' ? 'src' : 'href'
        url = node_el[key]
        if assets['removed_packages'].any? { |pkg| url.include?("/#{pkg}@") }
          node_el.remove
        elsif (path = assets['replacements'][url])
          node_el[key] = base_prefix + '/' + path
        elsif node_el.name == 'link' && url.empty?
          node_el.remove
        end
      end

      # 5. Conditional MathJax loading: retain full MathJax + SRE accessibility on pages containing math; omit heavy bundle on plain-text pages.
      content_text = html.css('.article-content, .card-abstract').map(&:text).join(' ')
      needs_math = (page.data['math'] == true) || (page.data['math'] != false && content_text.match?(/\$\$|\\\(|\\\[|\\begin\{/))
      if needs_math
        setup = html.at_css('script[src*="al_math/js/mathjax-setup.js"]')
        if setup
          cfg_node = Nokogiri::XML::Node.new('script', html)
          mbase = base_prefix + '/assets/third-party/mathjax-3.2.2/es5'
          cfg_node.content = "window.SREfeature={json:#{JSON.generate(mbase + '/sre/mathmaps/')}};window.MathJax.chtml={fontURL:#{JSON.generate(mbase + '/output/chtml/fonts/woff-v2')}};window.MathJax.loader={paths:{mathjax:#{JSON.generate(mbase)}}};"
          setup.add_next_sibling(cfg_node)
        end
      else
        html.css('script#MathJax-script, script[src*="al_math/js/mathjax-setup.js"]').remove
      end

      html.css('a[href="/licensing/"]').each { |a_el| a_el['href'] = base_prefix + '/licensing/' }

      # 6. Hash final inline executable script bytes; same-origin imports remain permitted.
      hashes = html.css('script:not([src])').reject { |s| s['type'] == 'application/ld+json' }.map { |s| "'sha256-#{Base64.strict_encode64(Digest::SHA256.digest(s.content))}'" }.uniq
      csp = "default-src 'none'; base-uri 'self'; script-src 'self' #{hashes.join(' ')}; script-src-attr 'none'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self' data:; connect-src 'self'; media-src 'none'; frame-src 'none'; object-src 'none'; form-action 'none';"
      csp_node = head.at_css('meta[http-equiv="Content-Security-Policy"]')
      csp_node['content'] = csp if csp_node
      page.output = html.to_html
    end
  end
end
Jekyll::Hooks.register :site, :post_read do |site|
  SitePublication.gate(site)
end
Jekyll::Hooks.register :site, :post_render do |site|
  SitePublication.present(site)
end
