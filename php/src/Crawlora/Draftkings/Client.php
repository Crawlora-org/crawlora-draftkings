<?php

declare(strict_types=1);

namespace Crawlora\Draftkings;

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

    public const PLATFORM = 'draftkings';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 31;
    public const OPERATION_IDS = ["draftkings-casino-cleopatra-guide", "draftkings-casino-directory", "draftkings-casino-slots-categories", "draftkings-casino-slots-guide", "draftkings-casino-wheel-of-fortune-guide", "draftkings-dfs-glossary", "draftkings-dfs-guide", "draftkings-dfs-nfl-best-ball-featured-contests", "draftkings-dfs-rules-and-scoring", "draftkings-dfs-sports", "draftkings-event", "draftkings-event-context", "draftkings-event-markets", "draftkings-featured-leagues", "draftkings-futures", "draftkings-league-events", "draftkings-leagues", "draftkings-live", "draftkings-odds", "draftkings-pick6-rule-page", "draftkings-pick6-rules", "draftkings-pick6-sports", "draftkings-predictions-availability", "draftkings-predictions-categories", "draftkings-predictions-rules", "draftkings-quick-links", "draftkings-racing-race-info", "draftkings-racing-schedule", "draftkings-racing-tracks", "draftkings-team", "draftkings-teams"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"draftkings-casino-cleopatra-guide": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-casino-cleopatra-guide", "method": "GET", "params": [], "path": "/draftkings/casino/slots/cleopatra-guide", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-casino-directory": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-casino-directory", "method": "GET", "params": [], "path": "/draftkings/casino/directory", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-casino-slots-categories": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-casino-slots-categories", "method": "GET", "params": [], "path": "/draftkings/casino/slots/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-casino-slots-guide": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-casino-slots-guide", "method": "GET", "params": [], "path": "/draftkings/casino/slots-guide", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-casino-wheel-of-fortune-guide": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-casino-wheel-of-fortune-guide", "method": "GET", "params": [], "path": "/draftkings/casino/slots/wheel-of-fortune-guide", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-dfs-glossary": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-dfs-glossary", "method": "GET", "params": [], "path": "/draftkings/dfs/glossary", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-dfs-guide": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-dfs-guide", "method": "GET", "params": [], "path": "/draftkings/dfs/guide", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-dfs-nfl-best-ball-featured-contests": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-dfs-nfl-best-ball-featured-contests", "method": "GET", "params": [], "path": "/draftkings/dfs/nfl-best-ball/featured-contests", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-dfs-rules-and-scoring": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-dfs-rules-and-scoring", "method": "GET", "params": [], "path": "/draftkings/dfs/rules-and-scoring", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-dfs-sports": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-dfs-sports", "method": "GET", "params": [], "path": "/draftkings/dfs/sports", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-event": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-event", "method": "GET", "params": [{"description": "Numeric DraftKings event id", "in": "query", "name": "event_id", "required": true, "type": "string", "x-example": "34240140"}], "path": "/draftkings/sportsbook/event", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "draftkings-event-context": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-event-context", "method": "GET", "params": [{"description": "Numeric DraftKings event id", "in": "query", "name": "event_id", "required": true, "type": "string", "x-example": "34522271"}], "path": "/draftkings/sportsbook/event-context", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "draftkings-event-markets": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-event-markets", "method": "GET", "params": [{"description": "Numeric DraftKings event id", "in": "query", "name": "event_id", "required": true, "type": "string", "x-example": "34497667"}, {"description": "Numeric DraftKings market subcategory id", "in": "query", "name": "subcategory_id", "required": true, "type": "string", "x-example": "6354"}], "path": "/draftkings/sportsbook/event-markets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_id", "required": true, "type": "string"}, {"in": "query", "name": "subcategory_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "draftkings-featured-leagues": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-featured-leagues", "method": "GET", "params": [], "path": "/draftkings/sportsbook/featured-leagues", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-futures": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-futures", "method": "GET", "params": [{"description": "Numeric DraftKings league id", "in": "query", "name": "league_id", "required": true, "type": "string", "x-example": "84240"}, {"description": "Numeric DraftKings futures market subcategory id", "in": "query", "name": "subcategory_id", "required": true, "type": "string", "x-example": "17279"}], "path": "/draftkings/sportsbook/futures", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "league_id", "required": true, "type": "string"}, {"in": "query", "name": "subcategory_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "draftkings-league-events": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-league-events", "method": "GET", "params": [{"description": "Numeric DraftKings league id", "in": "query", "name": "league_id", "required": true, "type": "string", "x-example": "84240"}], "path": "/draftkings/sportsbook/league-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "league_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "draftkings-leagues": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-leagues", "method": "GET", "params": [], "path": "/draftkings/sportsbook/leagues", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-live": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-live", "method": "GET", "params": [], "path": "/draftkings/sportsbook/live", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-odds": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-odds", "method": "GET", "params": [{"description": "Numeric DraftKings league id", "in": "query", "name": "league_id", "required": true, "type": "string", "x-example": "84240"}], "path": "/draftkings/sportsbook/odds", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "league_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "draftkings-pick6-rule-page": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-pick6-rule-page", "method": "GET", "params": [{"description": "Sport/format slug listed by draftkings_pick6_rules", "enum": ["nfl", "nba", "nhl", "pga-full-tournament", "pga-single-round", "mlb", "wnba", "nascar", "cfb", "cbb", "soccer", "valorant", "miscellaneous", "league-of-legends", "counter-strike", "call-of-duty", "nfl-season-long", "nba-season-long"], "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "pga-single-round"}], "path": "/draftkings/pick6/rules/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-pick6-rules": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-pick6-rules", "method": "GET", "params": [], "path": "/draftkings/pick6/rules", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-pick6-sports": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-pick6-sports", "method": "GET", "params": [], "path": "/draftkings/pick6/sports", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-predictions-availability": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-predictions-availability", "method": "GET", "params": [], "path": "/draftkings/predictions/availability", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-predictions-categories": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-predictions-categories", "method": "GET", "params": [], "path": "/draftkings/predictions/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-predictions-rules": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-predictions-rules", "method": "GET", "params": [], "path": "/draftkings/predictions/rules", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-quick-links": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-quick-links", "method": "GET", "params": [], "path": "/draftkings/sportsbook/quick-links", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-racing-race-info": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-racing-race-info", "method": "GET", "params": [{"description": "Race ID from the public Racing schedule", "in": "path", "name": "race_id", "required": true, "type": "integer", "x-example": 381519098}], "path": "/draftkings/racing/race/{race_id}", "pathParams": ["race_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-racing-schedule": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-racing-schedule", "method": "GET", "params": [], "path": "/draftkings/racing/schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-racing-tracks": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-racing-tracks", "method": "GET", "params": [], "path": "/draftkings/racing/tracks", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "draftkings-team": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-team", "method": "GET", "params": [{"description": "Numeric DraftKings team id", "in": "query", "name": "team_id", "required": true, "type": "string", "x-example": "18454"}, {"description": "Sport: football, hockey, basketball, baseball", "enum": ["football", "hockey", "basketball", "baseball"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "football"}, {"description": "Lowercase DraftKings team slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "arizona-cardinals"}], "path": "/draftkings/sportsbook/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team_id", "required": true, "type": "string"}, {"enum": ["football", "hockey", "basketball", "baseball"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "draftkings-teams": {"bodyParam": null, "bodyRequired": false, "id": "draftkings-teams", "method": "GET", "params": [{"description": "League: nfl, nhl, nba, cbb, mlb, cfb", "enum": ["nfl", "nhl", "nba", "cbb", "mlb", "cfb"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}], "path": "/draftkings/sportsbook/teams", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nhl", "nba", "cbb", "mlb", "cfb"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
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
            'User-Agent: crawlora-draftkings-php/0.1.0',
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

    public function casino_directory(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-casino-directory", $params, $responseType);
    }
    public function casino_slots_guide(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-casino-slots-guide", $params, $responseType);
    }
    public function casino_slots_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-casino-slots-categories", $params, $responseType);
    }
    public function casino_cleopatra_guide(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-casino-cleopatra-guide", $params, $responseType);
    }
    public function casino_wheel_of_fortune_guide(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-casino-wheel-of-fortune-guide", $params, $responseType);
    }
    public function dfs_glossary(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-dfs-glossary", $params, $responseType);
    }
    public function dfs_guide(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-dfs-guide", $params, $responseType);
    }
    public function dfs_nfl_best_ball_featured_contests(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-dfs-nfl-best-ball-featured-contests", $params, $responseType);
    }
    public function dfs_rules_and_scoring(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-dfs-rules-and-scoring", $params, $responseType);
    }
    public function dfs_sports(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-dfs-sports", $params, $responseType);
    }
    public function pick6_rules(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-pick6-rules", $params, $responseType);
    }
    public function pick6_rule_page(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-pick6-rule-page", $params, $responseType);
    }
    public function pick6_sports(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-pick6-sports", $params, $responseType);
    }
    public function predictions_availability(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-predictions-availability", $params, $responseType);
    }
    public function predictions_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-predictions-categories", $params, $responseType);
    }
    public function predictions_rules(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-predictions-rules", $params, $responseType);
    }
    public function racing_race_info(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-racing-race-info", $params, $responseType);
    }
    public function racing_schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-racing-schedule", $params, $responseType);
    }
    public function racing_tracks(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-racing-tracks", $params, $responseType);
    }
    public function event(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-event", $params, $responseType);
    }
    public function event_context(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-event-context", $params, $responseType);
    }
    public function event_markets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-event-markets", $params, $responseType);
    }
    public function featured_leagues(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-featured-leagues", $params, $responseType);
    }
    public function futures(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-futures", $params, $responseType);
    }
    public function league_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-league-events", $params, $responseType);
    }
    public function leagues(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-leagues", $params, $responseType);
    }
    public function live(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-live", $params, $responseType);
    }
    public function odds(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-odds", $params, $responseType);
    }
    public function quick_links(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-quick-links", $params, $responseType);
    }
    public function team(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-team", $params, $responseType);
    }
    public function teams(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("draftkings-teams", $params, $responseType);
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
