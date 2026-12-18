#!/usr/bin/env ruby
# Set a last-modified date only for changes made after publication.

require 'open3'
require 'time'

# Front matter is not available during a post's :post_init hook.
Jekyll::Hooks.register :site, :post_read do |site|
  site.posts.docs.each do |post|
    commit_count, count_status = Open3.capture2('git', 'rev-list', '--count', 'HEAD', '--', post.path)
    next unless count_status.success? && commit_count.to_i > 1

    lastmod_date, date_status = Open3.capture2('git', 'log', '-1', '--pretty=%aI', '--', post.path)
    next unless date_status.success? && !lastmod_date.strip.empty?

    begin
      modified = Time.iso8601(lastmod_date.strip)
      if modified > post.date
        post.data['last_modified_at'] = modified.iso8601
      else
        post.data.delete('last_modified_at')
      end
    rescue ArgumentError
      Jekyll.logger.warn 'Last modified:', "Invalid git timestamp for #{post.path}"
    end
  end
end
