source 'https://rubygems.org'

gem 'jekyll'

# Core plugins that directly affect site building
group :jekyll_plugins do
    gem 'jekyll-archives-v2'
    gem 'jekyll-cache-bust'
    gem 'jekyll-feed'
    gem 'jekyll-get-json'
    gem 'jekyll-imagemagick'
    gem 'jekyll-link-attributes'
    gem 'jekyll-paginate-v2'
    gem 'jekyll-regex-replace'
    gem 'jekyll-scholar'
    gem 'jekyll-sitemap'
    gem 'jekyll-socials'
    gem 'jekyll-tabs'
    gem 'jekyll-toc'

end

# Gems for development or external data fetching (outside :jekyll_plugins)
group :other_plugins do
    gem 'observer'       # used by jekyll-scholar
end

# Gems for al-folio plugins
group :al_folio_plugins do
    gem 'al_folio_core', '= 1.0.15'
    gem 'al_icons', '= 1.0.0'
    gem 'al_folio_cv', '= 1.0.2'
    gem 'al_folio_distill', '= 1.0.3'
    gem 'al_folio_upgrade', '= 1.0.3'

    gem 'al_search', '= 1.0.3'
    gem 'al_math', '= 1.0.2'

    gem 'al_email_protect', '= 1.0.1'
end

# Targeted security fixes; other locked versions remain unchanged.
gem 'activesupport', '= 8.0.5.2'
gem 'addressable', '= 2.9.1'
gem 'nokogiri', '= 1.19.5'
