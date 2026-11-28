require "json"
require "net/http"
require "uri"

module Crawlora
  module Draftkings
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"draftkings-casino-cleopatra-guide": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-casino-cleopatra-guide", "method": "GET", "params": [], "path": "/draftkings/casino/slots/cleopatra-guide", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-casino-directory": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-casino-directory", "method": "GET", "params": [], "path": "/draftkings/casino/directory", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-casino-slots-categories": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-casino-slots-categories", "method": "GET", "params": [], "path": "/draftkings/casino/slots/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-casino-slots-guide": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-casino-slots-guide", "method": "GET", "params": [], "path": "/draftkings/casino/slots-guide", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-casino-wheel-of-fortune-guide": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-casino-wheel-of-fortune-guide", "method": "GET", "params": [], "path": "/draftkings/casino/slots/wheel-of-fortune-guide", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-dfs-glossary": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-dfs-glossary", "method": "GET", "params": [], "path": "/draftkings/dfs/glossary", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-dfs-guide": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-dfs-guide", "method": "GET", "params": [], "path": "/draftkings/dfs/guide", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-dfs-nfl-best-ball-featured-contests": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-dfs-nfl-best-ball-featured-contests", "method": "GET", "params": [], "path": "/draftkings/dfs/nfl-best-ball/featured-contests", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-dfs-rules-and-scoring": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-dfs-rules-and-scoring", "method": "GET", "params": [], "path": "/draftkings/dfs/rules-and-scoring", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-dfs-sports": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-dfs-sports", "method": "GET", "params": [], "path": "/draftkings/dfs/sports", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-event": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-event", "method": "GET", "params": [{"description": "Numeric DraftKings event id", "in": "query", "name": "event_id", "required": true, "type": "string", "x-example": "34240140"}], "path": "/draftkings/sportsbook/event", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "draftkings-event-context": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-event-context", "method": "GET", "params": [{"description": "Numeric DraftKings event id", "in": "query", "name": "event_id", "required": true, "type": "string", "x-example": "34522271"}], "path": "/draftkings/sportsbook/event-context", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "draftkings-event-markets": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-event-markets", "method": "GET", "params": [{"description": "Numeric DraftKings event id", "in": "query", "name": "event_id", "required": true, "type": "string", "x-example": "34497667"}, {"description": "Numeric DraftKings market subcategory id", "in": "query", "name": "subcategory_id", "required": true, "type": "string", "x-example": "6354"}], "path": "/draftkings/sportsbook/event-markets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_id", "required": true, "type": "string"}, {"in": "query", "name": "subcategory_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "draftkings-featured-leagues": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-featured-leagues", "method": "GET", "params": [], "path": "/draftkings/sportsbook/featured-leagues", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-futures": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-futures", "method": "GET", "params": [{"description": "Numeric DraftKings league id", "in": "query", "name": "league_id", "required": true, "type": "string", "x-example": "84240"}, {"description": "Numeric DraftKings futures market subcategory id", "in": "query", "name": "subcategory_id", "required": true, "type": "string", "x-example": "17279"}], "path": "/draftkings/sportsbook/futures", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "league_id", "required": true, "type": "string"}, {"in": "query", "name": "subcategory_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "draftkings-league-events": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-league-events", "method": "GET", "params": [{"description": "Numeric DraftKings league id", "in": "query", "name": "league_id", "required": true, "type": "string", "x-example": "84240"}], "path": "/draftkings/sportsbook/league-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "league_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "draftkings-leagues": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-leagues", "method": "GET", "params": [], "path": "/draftkings/sportsbook/leagues", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-live": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-live", "method": "GET", "params": [], "path": "/draftkings/sportsbook/live", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-odds": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-odds", "method": "GET", "params": [{"description": "Numeric DraftKings league id", "in": "query", "name": "league_id", "required": true, "type": "string", "x-example": "84240"}], "path": "/draftkings/sportsbook/odds", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "league_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "draftkings-pick6-rule-page": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-pick6-rule-page", "method": "GET", "params": [{"description": "Sport/format slug listed by draftkings_pick6_rules", "enum": ["nfl", "nba", "nhl", "pga-full-tournament", "pga-single-round", "mlb", "wnba", "nascar", "cfb", "cbb", "soccer", "valorant", "miscellaneous", "league-of-legends", "counter-strike", "call-of-duty", "nfl-season-long", "nba-season-long"], "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "pga-single-round"}], "path": "/draftkings/pick6/rules/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-pick6-rules": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-pick6-rules", "method": "GET", "params": [], "path": "/draftkings/pick6/rules", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-pick6-sports": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-pick6-sports", "method": "GET", "params": [], "path": "/draftkings/pick6/sports", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-predictions-availability": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-predictions-availability", "method": "GET", "params": [], "path": "/draftkings/predictions/availability", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-predictions-categories": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-predictions-categories", "method": "GET", "params": [], "path": "/draftkings/predictions/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-predictions-rules": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-predictions-rules", "method": "GET", "params": [], "path": "/draftkings/predictions/rules", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-quick-links": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-quick-links", "method": "GET", "params": [], "path": "/draftkings/sportsbook/quick-links", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-racing-race-info": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-racing-race-info", "method": "GET", "params": [{"description": "Race ID from the public Racing schedule", "in": "path", "name": "race_id", "required": true, "type": "integer", "x-example": 381519098}], "path": "/draftkings/racing/race/{race_id}", "pathParams": ["race_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-racing-schedule": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-racing-schedule", "method": "GET", "params": [], "path": "/draftkings/racing/schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-racing-tracks": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-racing-tracks", "method": "GET", "params": [], "path": "/draftkings/racing/tracks", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-team": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-team", "method": "GET", "params": [{"description": "Numeric DraftKings team id", "in": "query", "name": "team_id", "required": true, "type": "string", "x-example": "18454"}, {"description": "Sport: football, hockey, basketball, baseball", "enum": ["football", "hockey", "basketball", "baseball"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "Lowercase DraftKings team slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "arizona-cardinals"}], "path": "/draftkings/sportsbook/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team_id", "required": true, "type": "string"}, {"enum": ["football", "hockey", "basketball", "baseball"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "draftkings-teams": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-teams", "method": "GET", "params": [{"description": "League: nfl, nhl, nba, cbb, mlb, cfb", "enum": ["nfl", "nhl", "nba", "cbb", "mlb", "cfb"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}], "path": "/draftkings/sportsbook/teams", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nhl", "nba", "cbb", "mlb", "cfb"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["draftkings-casino-cleopatra-guide", "draftkings-casino-directory", "draftkings-casino-slots-categories", "draftkings-casino-slots-guide", "draftkings-casino-wheel-of-fortune-guide", "draftkings-dfs-glossary", "draftkings-dfs-guide", "draftkings-dfs-nfl-best-ball-featured-contests", "draftkings-dfs-rules-and-scoring", "draftkings-dfs-sports", "draftkings-event", "draftkings-event-context", "draftkings-event-markets", "draftkings-featured-leagues", "draftkings-futures", "draftkings-league-events", "draftkings-leagues", "draftkings-live", "draftkings-odds", "draftkings-pick6-rule-page", "draftkings-pick6-rules", "draftkings-pick6-sports", "draftkings-predictions-availability", "draftkings-predictions-categories", "draftkings-predictions-rules", "draftkings-quick-links", "draftkings-racing-race-info", "draftkings-racing-schedule", "draftkings-racing-tracks", "draftkings-team", "draftkings-teams"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-draftkings-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('casino_directory') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-casino-directory', params, response_type: response_type)
      end
      define_method('casino_slots_guide') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-casino-slots-guide', params, response_type: response_type)
      end
      define_method('casino_slots_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-casino-slots-categories', params, response_type: response_type)
      end
      define_method('casino_cleopatra_guide') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-casino-cleopatra-guide', params, response_type: response_type)
      end
      define_method('casino_wheel_of_fortune_guide') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-casino-wheel-of-fortune-guide', params, response_type: response_type)
      end
      define_method('dfs_glossary') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-dfs-glossary', params, response_type: response_type)
      end
      define_method('dfs_guide') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-dfs-guide', params, response_type: response_type)
      end
      define_method('dfs_nfl_best_ball_featured_contests') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-dfs-nfl-best-ball-featured-contests', params, response_type: response_type)
      end
      define_method('dfs_rules_and_scoring') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-dfs-rules-and-scoring', params, response_type: response_type)
      end
      define_method('dfs_sports') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-dfs-sports', params, response_type: response_type)
      end
      define_method('pick6_rules') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-pick6-rules', params, response_type: response_type)
      end
      define_method('pick6_rule_page') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-pick6-rule-page', params, response_type: response_type)
      end
      define_method('pick6_sports') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-pick6-sports', params, response_type: response_type)
      end
      define_method('predictions_availability') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-predictions-availability', params, response_type: response_type)
      end
      define_method('predictions_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-predictions-categories', params, response_type: response_type)
      end
      define_method('predictions_rules') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-predictions-rules', params, response_type: response_type)
      end
      define_method('racing_race_info') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-racing-race-info', params, response_type: response_type)
      end
      define_method('racing_schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-racing-schedule', params, response_type: response_type)
      end
      define_method('racing_tracks') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-racing-tracks', params, response_type: response_type)
      end
      define_method('event') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-event', params, response_type: response_type)
      end
      define_method('event_context') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-event-context', params, response_type: response_type)
      end
      define_method('event_markets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-event-markets', params, response_type: response_type)
      end
      define_method('featured_leagues') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-featured-leagues', params, response_type: response_type)
      end
      define_method('futures') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-futures', params, response_type: response_type)
      end
      define_method('league_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-league-events', params, response_type: response_type)
      end
      define_method('leagues') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-leagues', params, response_type: response_type)
      end
      define_method('live') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-live', params, response_type: response_type)
      end
      define_method('odds') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-odds', params, response_type: response_type)
      end
      define_method('quick_links') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-quick-links', params, response_type: response_type)
      end
      define_method('team') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-team', params, response_type: response_type)
      end
      define_method('teams') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('draftkings-teams', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
