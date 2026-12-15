require "json"
require "net/http"
require "uri"

module Crawlora
  module Pgatour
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
      {"pgatour-cup-options": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-cup-options", "method": "GET", "params": [{"description": "Native ID from cup discovery, preserving leading zeroes", "in": "path", "name": "cup_id", "required": true, "type": "string"}, {"description": "Year from this cup's yearPills; omission selects its published current season", "in": "query", "name": "year", "type": "integer"}], "path": "/pgatour/cups/{cup_id}/options", "pathParams": ["cup_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pgatour-cup-standings": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-cup-standings", "method": "GET", "params": [{"description": "Native ID from cup discovery, preserving leading zeroes", "in": "path", "name": "cup_id", "required": true, "type": "string"}, {"description": "Year from this cup's options; omission selects the published current season", "in": "query", "name": "year", "type": "integer"}, {"description": "Native event mode; requires tournament_id", "enum": ["THROUGH_EVENT", "EVENT_ONLY"], "in": "query", "name": "query_type", "type": "string"}, {"description": "Short native tournament ID from this cup and year's options; requires query_type", "in": "query", "name": "tournament_id", "type": "string"}], "path": "/pgatour/cups/{cup_id}", "pathParams": ["cup_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "integer"}, {"enum": ["THROUGH_EVENT", "EVENT_ONLY"], "in": "query", "name": "query_type", "type": "string"}, {"in": "query", "name": "tournament_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-cups": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-cups", "method": "GET", "params": [], "path": "/pgatour/cups", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-hole-by-hole": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-hole-by-hole", "method": "GET", "params": [{"description": "Full native tournament ID such as R2026002", "in": "query", "name": "tournament_id", "required": true, "type": "string"}, {"description": "Round number from the response rounds list, 1 to 9; omit for the current round", "in": "query", "name": "round", "type": "integer"}], "path": "/pgatour/hole-by-hole", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tournament_id", "required": true, "type": "string"}, {"in": "query", "name": "round", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pgatour-leaderboard": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-leaderboard", "method": "GET", "params": [{"default": "R", "description": "R: PGA Tour; S: Champions; H: Korn Ferry; Y: Americas", "enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}], "path": "/pgatour/leaderboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-player": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-player", "method": "GET", "params": [{"description": "Numeric PGA TOUR player ID from /pgatour/players, preserving leading zeroes", "in": "path", "name": "player_id", "required": true, "type": "string"}], "path": "/pgatour/players/{player_id}", "pathParams": ["player_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-player-career": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-player-career", "method": "GET", "params": [{"description": "Numeric PGA TOUR player ID from /pgatour/players", "in": "path", "name": "player_id", "required": true, "type": "string"}], "path": "/pgatour/players/{player_id}/career", "pathParams": ["player_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-player-results": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-player-results", "method": "GET", "params": [{"description": "Numeric PGA TOUR player ID from /pgatour/players", "in": "path", "name": "player_id", "required": true, "type": "string"}, {"description": "Native result view; default season", "enum": ["season", "tournament", "course", "majors", "career"], "in": "query", "name": "type", "type": "string"}, {"description": "Tour code from this view's resultPills tour options, for example R or H", "in": "query", "name": "tour", "type": "string"}, {"description": "Four-digit season from the season view's resultPills (season view only)", "in": "query", "name": "season", "type": "string"}, {"description": "Short native tournament ID from the tournament view's resultPills, for example 490 (tournament view only)", "in": "query", "name": "tournament_id", "type": "string"}, {"description": "Native course ID from the course view's resultPills, for example 232 (course view only)", "in": "query", "name": "course_id", "type": "string"}], "path": "/pgatour/players/{player_id}/results", "pathParams": ["player_id"], "produces": ["application/json"], "queryParams": [{"enum": ["season", "tournament", "course", "majors", "career"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "tour", "type": "string"}, {"in": "query", "name": "season", "type": "string"}, {"in": "query", "name": "tournament_id", "type": "string"}, {"in": "query", "name": "course_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-player-stats": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-player-stats", "method": "GET", "params": [{"description": "Numeric PGA TOUR player ID from /pgatour/players", "in": "path", "name": "player_id", "required": true, "type": "string"}, {"description": "Tour code from this player's statOptions, for example R or H", "in": "query", "name": "tour", "type": "string"}, {"description": "Four-digit season from this player's statOptions for the selected tour", "in": "query", "name": "season", "type": "string"}], "path": "/pgatour/players/{player_id}/stats", "pathParams": ["player_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tour", "type": "string"}, {"in": "query", "name": "season", "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-players": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-players", "method": "GET", "params": [{"default": "R", "description": "R: PGA Tour; S: Champions; H: Korn Ferry; Y: Americas", "enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}], "path": "/pgatour/players", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-priority-rankings": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-priority-rankings", "method": "GET", "params": [{"default": "R", "description": "R: PGA Tour; S: Champions; H: Korn Ferry; Y: Americas", "enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}, {"description": "Four-digit year from the response yearPills; omit for the current table", "in": "query", "name": "year", "type": "integer"}], "path": "/pgatour/priority-rankings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pgatour-record-stat": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-record-stat", "method": "GET", "params": [{"description": "Record ID from /pgatour/records, such as 2-1-11", "in": "path", "name": "record_id", "required": true, "type": "string"}], "path": "/pgatour/records/{record_id}", "pathParams": ["record_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-records": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-records", "method": "GET", "params": [], "path": "/pgatour/records", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-schedule": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-schedule", "method": "GET", "params": [{"default": "R", "description": "R: PGA Tour; S: Champions; H: Korn Ferry; Y: Americas", "enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}, {"description": "Native season value from tour-specific season discovery; omission preserves source default", "in": "query", "name": "season", "type": "integer"}], "path": "/pgatour/schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pgatour-schedule-seasons": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-schedule-seasons", "method": "GET", "params": [{"description": "Native tour, defaultR", "enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}], "path": "/pgatour/schedule/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-scorecard": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-scorecard", "method": "GET", "params": [{"description": "Full native tournament ID such as R2026002", "in": "query", "name": "tournament_id", "required": true, "type": "string"}, {"description": "Numeric PGA TOUR player ID", "in": "query", "name": "player_id", "required": true, "type": "string"}], "path": "/pgatour/scorecard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tournament_id", "required": true, "type": "string"}, {"in": "query", "name": "player_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-scorecard-stats": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-scorecard-stats", "method": "GET", "params": [{"description": "Full native tournament ID such as R2026002", "in": "query", "name": "tournament_id", "required": true, "type": "string"}, {"description": "Numeric PGA TOUR player ID", "in": "query", "name": "player_id", "required": true, "type": "string"}], "path": "/pgatour/scorecard-stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tournament_id", "required": true, "type": "string"}, {"in": "query", "name": "player_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-shot-details": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-shot-details", "method": "GET", "params": [{"description": "Full native tournament ID such as R2026002", "in": "query", "name": "tournament_id", "required": true, "type": "string"}, {"description": "Numeric PGA TOUR player ID", "in": "query", "name": "player_id", "required": true, "type": "string"}, {"description": "Round number from /pgatour/scorecard roundScores[].roundNumber", "in": "query", "name": "round", "required": true, "type": "integer"}], "path": "/pgatour/shot-details", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tournament_id", "required": true, "type": "string"}, {"in": "query", "name": "player_id", "required": true, "type": "string"}, {"in": "query", "name": "round", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "pgatour-signature-standings": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-signature-standings", "method": "GET", "params": [], "path": "/pgatour/signature-standings", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-stat-detail": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-stat-detail", "method": "GET", "params": [{"description": "Native stat ID from statistics discovery; leading zeroes are significant", "in": "path", "name": "stat_id", "required": true, "type": "string"}, {"default": "R", "description": "Tour", "enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}, {"description": "Native year from this stat's options; omission selects the source default", "in": "query", "name": "year", "type": "integer"}, {"description": "Native event aggregation; requires tournament_id", "enum": ["THROUGH_EVENT", "EVENT_ONLY"], "in": "query", "name": "query_type", "type": "string"}, {"description": "Native tournament ID from this stat and year's options; requires query_type", "in": "query", "name": "tournament_id", "type": "string"}], "path": "/pgatour/stats/{stat_id}", "pathParams": ["stat_id"], "produces": ["application/json"], "queryParams": [{"enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}, {"enum": ["THROUGH_EVENT", "EVENT_ONLY"], "in": "query", "name": "query_type", "type": "string"}, {"in": "query", "name": "tournament_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-stat-options": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-stat-options", "method": "GET", "params": [{"description": "Native stat ID from statistics discovery; leading zeroes are significant", "in": "path", "name": "stat_id", "required": true, "type": "string"}, {"default": "R", "description": "Tour", "enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}, {"description": "Native year from this stat's options", "in": "query", "name": "year", "type": "integer"}], "path": "/pgatour/stats/{stat_id}/options", "pathParams": ["stat_id"], "produces": ["application/json"], "queryParams": [{"enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pgatour-stats": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-stats", "method": "GET", "params": [{"default": "R", "description": "R: PGA Tour; S: Champions; H: Korn Ferry; Y: Americas", "enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}], "path": "/pgatour/stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-tournament-broadcast": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-broadcast", "method": "GET", "params": [{"description": "Four-digit native tournament URL year", "in": "path", "name": "year", "required": true, "type": "string"}, {"description": "Native tournament URL slug from link discovery", "in": "path", "name": "slug", "required": true, "type": "string"}, {"description": "Complete main-tour tournament ID", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/pgatour/tournaments/{year}/{slug}/{id}/broadcast", "pathParams": ["year", "slug", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-tournament-course-stats": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-course-stats", "method": "GET", "params": [{"description": "Canonical tournament URL year, matching the full ID", "in": "path", "name": "year", "required": true, "type": "string"}, {"description": "Canonical main-tour tournament URL slug from schedule", "in": "path", "name": "slug", "required": true, "type": "string"}, {"description": "Full native main-tour tournament ID, for example R2026457", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/pgatour/tournaments/{year}/{slug}/{id}/course-stats", "pathParams": ["year", "slug", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-tournament-field": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-field", "method": "GET", "params": [{"description": "Canonical tournament URL year, matching the full ID", "in": "path", "name": "year", "required": true, "type": "string"}, {"description": "Canonical main-tour tournament URL slug from schedule", "in": "path", "name": "slug", "required": true, "type": "string"}, {"description": "Full native main-tour tournament ID, for example R2026457", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/pgatour/tournaments/{year}/{slug}/{id}/field", "pathParams": ["year", "slug", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-tournament-leaderboard": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-leaderboard", "method": "GET", "params": [{"description": "Full native tournament ID such as R2026002", "in": "query", "name": "tournament_id", "required": true, "type": "string"}], "path": "/pgatour/tournament-leaderboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tournament_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-tournament-links": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-links", "method": "GET", "params": [], "path": "/pgatour/tournament-links", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-tournament-overview": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-overview", "method": "GET", "params": [{"description": "Canonical tournament URL year, matching the full ID", "in": "path", "name": "year", "required": true, "type": "string"}, {"description": "Canonical main-tour tournament URL slug from schedule", "in": "path", "name": "slug", "required": true, "type": "string"}, {"description": "Full native main-tour tournament ID, for example R2026457", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/pgatour/tournaments/{year}/{slug}/{id}/overview", "pathParams": ["year", "slug", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-tournament-past-results": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-past-results", "method": "GET", "params": [{"description": "Canonical tournament URL year, matching the full ID", "in": "path", "name": "year", "required": true, "type": "string"}, {"description": "Canonical main-tour tournament URL slug from schedule", "in": "path", "name": "slug", "required": true, "type": "string"}, {"description": "Full native main-tour tournament ID, for example R2026457", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/pgatour/tournaments/{year}/{slug}/{id}/past-results", "pathParams": ["year", "slug", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-tournament-tee-times": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-tee-times", "method": "GET", "params": [{"description": "Canonical tournament URL year, matching the full ID", "in": "path", "name": "year", "required": true, "type": "string"}, {"description": "Canonical main-tour tournament URL slug from schedule", "in": "path", "name": "slug", "required": true, "type": "string"}, {"description": "Full native main-tour tournament ID, for example R2026457", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/pgatour/tournaments/{year}/{slug}/{id}/tee-times", "pathParams": ["year", "slug", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-tournament-weather": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-weather", "method": "GET", "params": [{"description": "Four-digit native tournament URL year", "in": "path", "name": "year", "required": true, "type": "string"}, {"description": "Native tournament URL slug from link discovery", "in": "path", "name": "slug", "required": true, "type": "string"}, {"description": "Complete main-tour tournament ID", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/pgatour/tournaments/{year}/{slug}/{id}/weather", "pathParams": ["year", "slug", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["pgatour-cup-options", "pgatour-cup-standings", "pgatour-cups", "pgatour-hole-by-hole", "pgatour-leaderboard", "pgatour-player", "pgatour-player-career", "pgatour-player-results", "pgatour-player-stats", "pgatour-players", "pgatour-priority-rankings", "pgatour-record-stat", "pgatour-records", "pgatour-schedule", "pgatour-schedule-seasons", "pgatour-scorecard", "pgatour-scorecard-stats", "pgatour-shot-details", "pgatour-signature-standings", "pgatour-stat-detail", "pgatour-stat-options", "pgatour-stats", "pgatour-tournament-broadcast", "pgatour-tournament-course-stats", "pgatour-tournament-field", "pgatour-tournament-leaderboard", "pgatour-tournament-links", "pgatour-tournament-overview", "pgatour-tournament-past-results", "pgatour-tournament-tee-times", "pgatour-tournament-weather"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-pgatour-ruby/0.1.0", transport: nil)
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

            define_method('cups') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-cups', params, response_type: response_type)
      end
      define_method('cup_standings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-cup-standings', params, response_type: response_type)
      end
      define_method('cup_options') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-cup-options', params, response_type: response_type)
      end
      define_method('hole_by_hole') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-hole-by-hole', params, response_type: response_type)
      end
      define_method('leaderboard') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-leaderboard', params, response_type: response_type)
      end
      define_method('players') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-players', params, response_type: response_type)
      end
      define_method('player') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-player', params, response_type: response_type)
      end
      define_method('player_career') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-player-career', params, response_type: response_type)
      end
      define_method('player_results') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-player-results', params, response_type: response_type)
      end
      define_method('player_stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-player-stats', params, response_type: response_type)
      end
      define_method('priority_rankings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-priority-rankings', params, response_type: response_type)
      end
      define_method('records') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-records', params, response_type: response_type)
      end
      define_method('record_stat') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-record-stat', params, response_type: response_type)
      end
      define_method('schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-schedule', params, response_type: response_type)
      end
      define_method('schedule_seasons') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-schedule-seasons', params, response_type: response_type)
      end
      define_method('scorecard') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-scorecard', params, response_type: response_type)
      end
      define_method('scorecard_stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-scorecard-stats', params, response_type: response_type)
      end
      define_method('shot_details') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-shot-details', params, response_type: response_type)
      end
      define_method('signature_standings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-signature-standings', params, response_type: response_type)
      end
      define_method('stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-stats', params, response_type: response_type)
      end
      define_method('stat_detail') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-stat-detail', params, response_type: response_type)
      end
      define_method('stat_options') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-stat-options', params, response_type: response_type)
      end
      define_method('tournament_leaderboard') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-tournament-leaderboard', params, response_type: response_type)
      end
      define_method('tournament_links') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-tournament-links', params, response_type: response_type)
      end
      define_method('tournament_broadcast') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-tournament-broadcast', params, response_type: response_type)
      end
      define_method('tournament_course_stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-tournament-course-stats', params, response_type: response_type)
      end
      define_method('tournament_field') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-tournament-field', params, response_type: response_type)
      end
      define_method('tournament_overview') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-tournament-overview', params, response_type: response_type)
      end
      define_method('tournament_past_results') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-tournament-past-results', params, response_type: response_type)
      end
      define_method('tournament_tee_times') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-tournament-tee-times', params, response_type: response_type)
      end
      define_method('tournament_weather') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pgatour-tournament-weather', params, response_type: response_type)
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
