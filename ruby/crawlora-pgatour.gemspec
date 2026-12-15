require_relative "lib/crawlora/pgatour/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-pgatour"
  spec.version = Crawlora::Pgatour::VERSION
  spec.summary = "PGA TOUR API client for Crawlora (31 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted PGA TOUR API. Access tournament schedules, leaderboards, player statistics, records, and scorecards. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pgatour-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-pgatour", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-pgatour/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
