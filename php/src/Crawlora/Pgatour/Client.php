<?php

declare(strict_types=1);

namespace Crawlora\Pgatour;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'pgatour';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 31;
    public const OPERATION_IDS = ["pgatour-cup-options", "pgatour-cup-standings", "pgatour-cups", "pgatour-hole-by-hole", "pgatour-leaderboard", "pgatour-player", "pgatour-player-career", "pgatour-player-results", "pgatour-player-stats", "pgatour-players", "pgatour-priority-rankings", "pgatour-record-stat", "pgatour-records", "pgatour-schedule", "pgatour-schedule-seasons", "pgatour-scorecard", "pgatour-scorecard-stats", "pgatour-shot-details", "pgatour-signature-standings", "pgatour-stat-detail", "pgatour-stat-options", "pgatour-stats", "pgatour-tournament-broadcast", "pgatour-tournament-course-stats", "pgatour-tournament-field", "pgatour-tournament-leaderboard", "pgatour-tournament-links", "pgatour-tournament-overview", "pgatour-tournament-past-results", "pgatour-tournament-tee-times", "pgatour-tournament-weather"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"pgatour-cup-options": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-cup-options", "method": "GET", "params": [{"description": "Native ID from cup discovery, preserving leading zeroes", "in": "path", "name": "cup_id", "required": true, "type": "string"}, {"description": "Year from this cup's yearPills; omission selects its published current season", "in": "query", "name": "year", "type": "integer"}], "path": "/pgatour/cups/{cup_id}/options", "pathParams": ["cup_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pgatour-cup-standings": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-cup-standings", "method": "GET", "params": [{"description": "Native ID from cup discovery, preserving leading zeroes", "in": "path", "name": "cup_id", "required": true, "type": "string"}, {"description": "Year from this cup's options; omission selects the published current season", "in": "query", "name": "year", "type": "integer"}, {"description": "Native event mode; requires tournament_id", "enum": ["THROUGH_EVENT", "EVENT_ONLY"], "in": "query", "name": "query_type", "type": "string"}, {"description": "Short native tournament ID from this cup and year's options; requires query_type", "in": "query", "name": "tournament_id", "type": "string"}], "path": "/pgatour/cups/{cup_id}", "pathParams": ["cup_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "integer"}, {"enum": ["THROUGH_EVENT", "EVENT_ONLY"], "in": "query", "name": "query_type", "type": "string"}, {"in": "query", "name": "tournament_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-cups": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-cups", "method": "GET", "params": [], "path": "/pgatour/cups", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-hole-by-hole": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-hole-by-hole", "method": "GET", "params": [{"description": "Full native tournament ID such as R2026002", "in": "query", "name": "tournament_id", "required": true, "type": "string"}, {"description": "Round number from the response rounds list, 1 to 9; omit for the current round", "in": "query", "name": "round", "type": "integer"}], "path": "/pgatour/hole-by-hole", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tournament_id", "required": true, "type": "string"}, {"in": "query", "name": "round", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pgatour-leaderboard": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-leaderboard", "method": "GET", "params": [{"default": "R", "description": "R: PGA Tour; S: Champions; H: Korn Ferry; Y: Americas", "enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}], "path": "/pgatour/leaderboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-player": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-player", "method": "GET", "params": [{"description": "Numeric PGA TOUR player ID from /pgatour/players, preserving leading zeroes", "in": "path", "name": "player_id", "required": true, "type": "string"}], "path": "/pgatour/players/{player_id}", "pathParams": ["player_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-player-career": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-player-career", "method": "GET", "params": [{"description": "Numeric PGA TOUR player ID from /pgatour/players", "in": "path", "name": "player_id", "required": true, "type": "string"}], "path": "/pgatour/players/{player_id}/career", "pathParams": ["player_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-player-results": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-player-results", "method": "GET", "params": [{"description": "Numeric PGA TOUR player ID from /pgatour/players", "in": "path", "name": "player_id", "required": true, "type": "string"}, {"description": "Native result view; default season", "enum": ["season", "tournament", "course", "majors", "career"], "in": "query", "name": "type", "type": "string"}, {"description": "Tour code from this view's resultPills tour options, for example R or H", "in": "query", "name": "tour", "type": "string"}, {"description": "Four-digit season from the season view's resultPills (season view only)", "in": "query", "name": "season", "type": "string"}, {"description": "Short native tournament ID from the tournament view's resultPills, for example 490 (tournament view only)", "in": "query", "name": "tournament_id", "type": "string"}, {"description": "Native course ID from the course view's resultPills, for example 232 (course view only)", "in": "query", "name": "course_id", "type": "string"}], "path": "/pgatour/players/{player_id}/results", "pathParams": ["player_id"], "produces": ["application/json"], "queryParams": [{"enum": ["season", "tournament", "course", "majors", "career"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "tour", "type": "string"}, {"in": "query", "name": "season", "type": "string"}, {"in": "query", "name": "tournament_id", "type": "string"}, {"in": "query", "name": "course_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-player-stats": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-player-stats", "method": "GET", "params": [{"description": "Numeric PGA TOUR player ID from /pgatour/players", "in": "path", "name": "player_id", "required": true, "type": "string"}, {"description": "Tour code from this player's statOptions, for example R or H", "in": "query", "name": "tour", "type": "string"}, {"description": "Four-digit season from this player's statOptions for the selected tour", "in": "query", "name": "season", "type": "string"}], "path": "/pgatour/players/{player_id}/stats", "pathParams": ["player_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tour", "type": "string"}, {"in": "query", "name": "season", "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-players": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-players", "method": "GET", "params": [{"default": "R", "description": "R: PGA Tour; S: Champions; H: Korn Ferry; Y: Americas", "enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}], "path": "/pgatour/players", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-priority-rankings": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-priority-rankings", "method": "GET", "params": [{"default": "R", "description": "R: PGA Tour; S: Champions; H: Korn Ferry; Y: Americas", "enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}, {"description": "Four-digit year from the response yearPills; omit for the current table", "in": "query", "name": "year", "type": "integer"}], "path": "/pgatour/priority-rankings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pgatour-record-stat": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-record-stat", "method": "GET", "params": [{"description": "Record ID from /pgatour/records, such as 2-1-11", "in": "path", "name": "record_id", "required": true, "type": "string"}], "path": "/pgatour/records/{record_id}", "pathParams": ["record_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-records": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-records", "method": "GET", "params": [], "path": "/pgatour/records", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-schedule": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-schedule", "method": "GET", "params": [{"default": "R", "description": "R: PGA Tour; S: Champions; H: Korn Ferry; Y: Americas", "enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}, {"description": "Native season value from tour-specific season discovery; omission preserves source default", "in": "query", "name": "season", "type": "integer"}], "path": "/pgatour/schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pgatour-schedule-seasons": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-schedule-seasons", "method": "GET", "params": [{"description": "Native tour, defaultR", "enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}], "path": "/pgatour/schedule/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-scorecard": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-scorecard", "method": "GET", "params": [{"description": "Full native tournament ID such as R2026002", "in": "query", "name": "tournament_id", "required": true, "type": "string"}, {"description": "Numeric PGA TOUR player ID", "in": "query", "name": "player_id", "required": true, "type": "string"}], "path": "/pgatour/scorecard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tournament_id", "required": true, "type": "string"}, {"in": "query", "name": "player_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-scorecard-stats": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-scorecard-stats", "method": "GET", "params": [{"description": "Full native tournament ID such as R2026002", "in": "query", "name": "tournament_id", "required": true, "type": "string"}, {"description": "Numeric PGA TOUR player ID", "in": "query", "name": "player_id", "required": true, "type": "string"}], "path": "/pgatour/scorecard-stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tournament_id", "required": true, "type": "string"}, {"in": "query", "name": "player_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-shot-details": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-shot-details", "method": "GET", "params": [{"description": "Full native tournament ID such as R2026002", "in": "query", "name": "tournament_id", "required": true, "type": "string"}, {"description": "Numeric PGA TOUR player ID", "in": "query", "name": "player_id", "required": true, "type": "string"}, {"description": "Round number from /pgatour/scorecard roundScores[].roundNumber", "in": "query", "name": "round", "required": true, "type": "integer"}], "path": "/pgatour/shot-details", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tournament_id", "required": true, "type": "string"}, {"in": "query", "name": "player_id", "required": true, "type": "string"}, {"in": "query", "name": "round", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "pgatour-signature-standings": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-signature-standings", "method": "GET", "params": [], "path": "/pgatour/signature-standings", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-stat-detail": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-stat-detail", "method": "GET", "params": [{"description": "Native stat ID from statistics discovery; leading zeroes are significant", "in": "path", "name": "stat_id", "required": true, "type": "string"}, {"default": "R", "description": "Tour", "enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}, {"description": "Native year from this stat's options; omission selects the source default", "in": "query", "name": "year", "type": "integer"}, {"description": "Native event aggregation; requires tournament_id", "enum": ["THROUGH_EVENT", "EVENT_ONLY"], "in": "query", "name": "query_type", "type": "string"}, {"description": "Native tournament ID from this stat and year's options; requires query_type", "in": "query", "name": "tournament_id", "type": "string"}], "path": "/pgatour/stats/{stat_id}", "pathParams": ["stat_id"], "produces": ["application/json"], "queryParams": [{"enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}, {"enum": ["THROUGH_EVENT", "EVENT_ONLY"], "in": "query", "name": "query_type", "type": "string"}, {"in": "query", "name": "tournament_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-stat-options": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-stat-options", "method": "GET", "params": [{"description": "Native stat ID from statistics discovery; leading zeroes are significant", "in": "path", "name": "stat_id", "required": true, "type": "string"}, {"default": "R", "description": "Tour", "enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}, {"description": "Native year from this stat's options", "in": "query", "name": "year", "type": "integer"}], "path": "/pgatour/stats/{stat_id}/options", "pathParams": ["stat_id"], "produces": ["application/json"], "queryParams": [{"enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pgatour-stats": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-stats", "method": "GET", "params": [{"default": "R", "description": "R: PGA Tour; S: Champions; H: Korn Ferry; Y: Americas", "enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}], "path": "/pgatour/stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["R", "S", "H", "Y"], "in": "query", "name": "tour", "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-tournament-broadcast": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-broadcast", "method": "GET", "params": [{"description": "Four-digit native tournament URL year", "in": "path", "name": "year", "required": true, "type": "string"}, {"description": "Native tournament URL slug from link discovery", "in": "path", "name": "slug", "required": true, "type": "string"}, {"description": "Complete main-tour tournament ID", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/pgatour/tournaments/{year}/{slug}/{id}/broadcast", "pathParams": ["year", "slug", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-tournament-course-stats": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-course-stats", "method": "GET", "params": [{"description": "Canonical tournament URL year, matching the full ID", "in": "path", "name": "year", "required": true, "type": "string"}, {"description": "Canonical main-tour tournament URL slug from schedule", "in": "path", "name": "slug", "required": true, "type": "string"}, {"description": "Full native main-tour tournament ID, for example R2026457", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/pgatour/tournaments/{year}/{slug}/{id}/course-stats", "pathParams": ["year", "slug", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-tournament-field": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-field", "method": "GET", "params": [{"description": "Canonical tournament URL year, matching the full ID", "in": "path", "name": "year", "required": true, "type": "string"}, {"description": "Canonical main-tour tournament URL slug from schedule", "in": "path", "name": "slug", "required": true, "type": "string"}, {"description": "Full native main-tour tournament ID, for example R2026457", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/pgatour/tournaments/{year}/{slug}/{id}/field", "pathParams": ["year", "slug", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-tournament-leaderboard": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-leaderboard", "method": "GET", "params": [{"description": "Full native tournament ID such as R2026002", "in": "query", "name": "tournament_id", "required": true, "type": "string"}], "path": "/pgatour/tournament-leaderboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tournament_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pgatour-tournament-links": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-links", "method": "GET", "params": [], "path": "/pgatour/tournament-links", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-tournament-overview": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-overview", "method": "GET", "params": [{"description": "Canonical tournament URL year, matching the full ID", "in": "path", "name": "year", "required": true, "type": "string"}, {"description": "Canonical main-tour tournament URL slug from schedule", "in": "path", "name": "slug", "required": true, "type": "string"}, {"description": "Full native main-tour tournament ID, for example R2026457", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/pgatour/tournaments/{year}/{slug}/{id}/overview", "pathParams": ["year", "slug", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-tournament-past-results": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-past-results", "method": "GET", "params": [{"description": "Canonical tournament URL year, matching the full ID", "in": "path", "name": "year", "required": true, "type": "string"}, {"description": "Canonical main-tour tournament URL slug from schedule", "in": "path", "name": "slug", "required": true, "type": "string"}, {"description": "Full native main-tour tournament ID, for example R2026457", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/pgatour/tournaments/{year}/{slug}/{id}/past-results", "pathParams": ["year", "slug", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-tournament-tee-times": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-tee-times", "method": "GET", "params": [{"description": "Canonical tournament URL year, matching the full ID", "in": "path", "name": "year", "required": true, "type": "string"}, {"description": "Canonical main-tour tournament URL slug from schedule", "in": "path", "name": "slug", "required": true, "type": "string"}, {"description": "Full native main-tour tournament ID, for example R2026457", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/pgatour/tournaments/{year}/{slug}/{id}/tee-times", "pathParams": ["year", "slug", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pgatour-tournament-weather": {"bodyParam": null, "bodyRequired": false, "id": "pgatour-tournament-weather", "method": "GET", "params": [{"description": "Four-digit native tournament URL year", "in": "path", "name": "year", "required": true, "type": "string"}, {"description": "Native tournament URL slug from link discovery", "in": "path", "name": "slug", "required": true, "type": "string"}, {"description": "Complete main-tour tournament ID", "in": "path", "name": "id", "required": true, "type": "string"}], "path": "/pgatour/tournaments/{year}/{slug}/{id}/weather", "pathParams": ["year", "slug", "id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-pgatour-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function cups(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-cups", $params, $responseType);
    }
    public function cup_standings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-cup-standings", $params, $responseType);
    }
    public function cup_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-cup-options", $params, $responseType);
    }
    public function hole_by_hole(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-hole-by-hole", $params, $responseType);
    }
    public function leaderboard(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-leaderboard", $params, $responseType);
    }
    public function players(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-players", $params, $responseType);
    }
    public function player(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-player", $params, $responseType);
    }
    public function player_career(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-player-career", $params, $responseType);
    }
    public function player_results(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-player-results", $params, $responseType);
    }
    public function player_stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-player-stats", $params, $responseType);
    }
    public function priority_rankings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-priority-rankings", $params, $responseType);
    }
    public function records(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-records", $params, $responseType);
    }
    public function record_stat(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-record-stat", $params, $responseType);
    }
    public function schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-schedule", $params, $responseType);
    }
    public function schedule_seasons(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-schedule-seasons", $params, $responseType);
    }
    public function scorecard(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-scorecard", $params, $responseType);
    }
    public function scorecard_stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-scorecard-stats", $params, $responseType);
    }
    public function shot_details(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-shot-details", $params, $responseType);
    }
    public function signature_standings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-signature-standings", $params, $responseType);
    }
    public function stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-stats", $params, $responseType);
    }
    public function stat_detail(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-stat-detail", $params, $responseType);
    }
    public function stat_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-stat-options", $params, $responseType);
    }
    public function tournament_leaderboard(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-tournament-leaderboard", $params, $responseType);
    }
    public function tournament_links(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-tournament-links", $params, $responseType);
    }
    public function tournament_broadcast(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-tournament-broadcast", $params, $responseType);
    }
    public function tournament_course_stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-tournament-course-stats", $params, $responseType);
    }
    public function tournament_field(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-tournament-field", $params, $responseType);
    }
    public function tournament_overview(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-tournament-overview", $params, $responseType);
    }
    public function tournament_past_results(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-tournament-past-results", $params, $responseType);
    }
    public function tournament_tee_times(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-tournament-tee-times", $params, $responseType);
    }
    public function tournament_weather(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pgatour-tournament-weather", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
