#!/usr/bin/env ruby
# Hash-bound local-candidate PDF check. Does not grant publication permission.
require 'yaml'
require 'digest'
require 'optparse'
root=File.expand_path('..',__dir__);output=File.join(root,'_site')
OptionParser.new{|p|p.on('--output PATH'){|v|output=File.expand_path(v)}}.parse!
registry=YAML.safe_load(File.read(File.join(root,'_data/documents.yml')),permitted_classes:[],aliases:false)
abort 'Document registry must be a list' unless registry.is_a?(Array)
allowed={}
registry.each do |d|
 abort 'Document lacks local-candidate/safety/metadata review' unless d['local_candidate_approved']==true && (d['publication_approved']==false || (d['publication_approved']==true && !d['owner_publication_approval_record'].to_s.strip.empty?)) && d['safety_reviewed']==true && d['metadata_reviewed']==true && !d['approval_record'].to_s.strip.empty?
 path=d['path'].to_s
 abort 'Invalid document path' unless path.match?(%r{\A/assets/documents/[a-z0-9][a-z0-9.-]*\.pdf\z})
 abort 'Invalid article relation' unless d['article_url'].to_s.match?(%r{\A/[a-z0-9/-]+/\z})
 abort 'Duplicate PDF path' if allowed.key?(path)
 f=File.join(root,path.delete_prefix('/'))
 abort "Missing/altered PDF #{path}" unless File.file?(f) && !File.symlink?(f) && File.binread(f,5)=='%PDF-' && Digest::SHA256.file(f).hexdigest==d['sha256']
 allowed[path]=d
end
Dir.glob(File.join(root,'assets/documents/**/*')).select{|f|File.file?(f)}.each{|f|abort 'Unregistered source PDF asset' unless allowed.key?(f.delete_prefix(root))}
Dir.glob(File.join(output,'**/*')).select{|f|File.file?(f)}.each do |f|
 abort 'Source archive exposed' if %w[.zip .docx .tex .bib .ipynb].include?(File.extname(f).downcase)
 next unless File.extname(f).downcase=='.pdf'
 d=allowed[f.delete_prefix(output)]
 abort 'Unregistered/altered output PDF' unless d && Digest::SHA256.file(f).hexdigest==d['sha256']
end
puts "Document gate passed: #{allowed.size} individually reviewed local-candidate PDFs; public approval recorded for #{allowed.values.count{|d|d['publication_approved']==true}}."
