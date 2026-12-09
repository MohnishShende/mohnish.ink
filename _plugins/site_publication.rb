# Site-owned release boundary and presentation corrections. No gem templates are shadowed.
require 'nokogiri'
require 'digest'
require 'json'
require 'uri'
require 'base64'
module SitePublication
  PAGES = %w[_pages/about.md _pages/biography.md _pages/publications.md _pages/investigative-research.md _pages/essays.md _pages/intelligence-osint.md _pages/cv.md _pages/404.md _pages/licensing.md _pages/publications-feed.xml robots.txt].freeze
  SOURCE_FILES = PAGES + %w[CNAME LICENSE-CODE.md LICENSE-CONTENT.md THIRD-PARTY-NOTICES.md _data/production.json _data/local_assets.json _data/publication_catalog.json Gemfile Gemfile.lock .gitignore LICENSE _config.yml README.md _plugins/site_publication.rb _layouts/research.liquid _layouts/research_article.liquid _layouts/research_cv.liquid _layouts/publication_record.liquid _includes/site/article-card.liquid _includes/site/approved-document.liquid _includes/site/research-index.liquid _includes/site/publication-record.liquid _data/cv.yml _data/documents.yml _data/socials.yml _data/research_sections.json _data/publication_allowlist.json _data/article_cards.json _data/illustrations.json assets/identity/research.css assets/identity/preferences.js assets/identity/mohnish-illustration.webp assets/research/migration.css assets/research/presentation.css bin/build-site.py bin/check-publication-documents.rb .github/workflows/pages.yml]
  def self.stop(message)
    raise Jekyll::Errors::FatalException, "Publication gate: #{message}"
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
  def self.present(site)
    review = site.config['publication_mode'] == 'local_review'
    all = site.pages + site.collections.values.flat_map(&:docs)
    all.each do |page|
      next unless page.output_ext == '.html'
      html = Nokogiri::HTML(page.output)
      if review
        html.at_css('meta[name="robots"]')&.remove
        n = Nokogiri::XML::Node.new('meta', html); n['name'] = 'robots'; n['content'] = 'noindex, nofollow'; html.at_css('head').add_child(n)
      end
      if page.respond_to?(:collection) && page.collection.label == 'research'
        meta = (site.data['article_cards'] || {})[page.data['permalink']] || {}
        html.css('meta[name="author"]').remove
        if meta['authors'].is_a?(Array) && !meta['authors'].empty?
          n = Nokogiri::XML::Node.new('meta', html); n['name'] = 'author'; n['content'] = meta['authors'].join(', '); html.at_css('head').add_child(n)
        end
        if meta['summary'] && (n = html.at_css('meta[name="description"]'))
          n['content'] = meta['summary']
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
            h['class'] = [h['class'], "source-heading-#{old}"].compact.join(' '); h.name = "h#{level}"
          end
          area.css('[href],[src]').each do |n|
            %w[href src].each { |key| n[key] = site.config['baseurl'].to_s + n[key].delete_prefix('/al-folio') if n[key]&.start_with?('/al-folio/') }
          end
          area.css('img').each do |img|
            name = File.basename(URI.parse(img['src']).path)
            info = (site.data['illustrations'] || {})[name]
            next unless info
            img['alt'] = info['alt']
            if info['description']
              id = 'description-' + name.delete_suffix('.webp')
              n = Nokogiri::XML::Node.new('span', html); n['id'] = id; n['class'] = 'image-description'; n.content = info['description']; img.add_next_sibling(n); img['aria-describedby'] = id
            end
          end
        end
      end
      if page.respond_to?(:collection) && page.collection.label == 'research' && page.data['publication_key']
        paper = site.data['publication_catalog'][page.data['publication_key']]
        fields = {'citation_title'=>paper['title'], 'citation_doi'=>paper['doi'], 'citation_pdf_url'=>site.config['url'].to_s + site.config['baseurl'].to_s + paper['pdf_path']}
        fields['citation_publication_date'] = paper['publication_date'] if paper['publication_date']
        fields.each { |key,value| n=Nokogiri::XML::Node.new('meta',html);n['name']=key;n['content']=value;html.at_css('head').add_child(n) }
        paper['authors'].each { |value| n=Nokogiri::XML::Node.new('meta',html);n['name']='citation_author';n['content']=value;html.at_css('head').add_child(n) }
      end
      n=Nokogiri::XML::Node.new('link',html);n['rel']='alternate';n['type']='application/rss+xml';n['title']='Publications';n['href']=site.config['baseurl'].to_s+'/publications.xml';html.at_css('head').add_child(n)
      # Localize exact pinned resources; no gem-owned runtime is changed.
      assets = site.data.fetch('local_assets')
      html.css('link[href],script[src]').each do |n|
        key = n.name == 'script' ? 'src' : 'href'
        url = n[key]
        if assets['removed_packages'].any? { |pkg| url.include?("/#{pkg}@") }
          n.remove
        elsif (path = assets['replacements'][url])
          n[key] = site.config['baseurl'].to_s + '/' + path
        elsif n.name == 'link' && url.empty?
          n.remove
        end
      end
      setup = html.at_css('script[src*="al_math/js/mathjax-setup.js"]')
      if setup
        n = Nokogiri::XML::Node.new('script', html)
        base = site.config['baseurl'].to_s + '/assets/third-party/mathjax-3.2.2/es5'
        n.content = "window.SREfeature={json:#{JSON.generate(base + '/sre/mathmaps/')}};window.MathJax.chtml={fontURL:#{JSON.generate(base + '/output/chtml/fonts/woff-v2')}};window.MathJax.loader={paths:{mathjax:#{JSON.generate(base)}}};"
        setup.add_next_sibling(n)
      end
      html.css('a[href="/licensing/"]').each { |n| n['href'] = site.config['baseurl'].to_s + '/licensing/' }
      # Hash final inline script bytes; same-origin imports remain permitted.
      hashes = html.css('script:not([src])').map { |n| "'sha256-#{Base64.strict_encode64(Digest::SHA256.digest(n.content))}'" }.uniq
      csp = "default-src 'none'; base-uri 'self'; script-src 'self' #{hashes.join(' ')}; script-src-attr 'none'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self' data:; connect-src 'self'; media-src 'none'; frame-src 'none'; object-src 'none'; form-action 'none';"
      node = html.at_css('meta[http-equiv="Content-Security-Policy"]')
      node['content'] = csp if node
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
