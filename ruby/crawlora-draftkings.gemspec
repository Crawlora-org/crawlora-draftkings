require_relative "lib/crawlora/draftkings/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-draftkings"
  spec.version = Crawlora::Draftkings::VERSION
  spec.summary = "DraftKings API client for Crawlora (31 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted DraftKings API. Access public sportsbook, racing, daily fantasy, Pick6, casino, and prediction-market catalogues. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=draftkings-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-draftkings", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-draftkings/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
