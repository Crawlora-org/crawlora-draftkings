package net.crawlora.draftkings;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the DraftKings endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 31;
    public static final List<String> OPERATION_IDS = List.of(
            "draftkings-casino-cleopatra-guide",
            "draftkings-casino-directory",
            "draftkings-casino-slots-categories",
            "draftkings-casino-slots-guide",
            "draftkings-casino-wheel-of-fortune-guide",
            "draftkings-dfs-glossary",
            "draftkings-dfs-guide",
            "draftkings-dfs-nfl-best-ball-featured-contests",
            "draftkings-dfs-rules-and-scoring",
            "draftkings-dfs-sports",
            "draftkings-event",
            "draftkings-event-context",
            "draftkings-event-markets",
            "draftkings-featured-leagues",
            "draftkings-futures",
            "draftkings-league-events",
            "draftkings-leagues",
            "draftkings-live",
            "draftkings-odds",
            "draftkings-pick6-rule-page",
            "draftkings-pick6-rules",
            "draftkings-pick6-sports",
            "draftkings-predictions-availability",
            "draftkings-predictions-categories",
            "draftkings-predictions-rules",
            "draftkings-quick-links",
            "draftkings-racing-race-info",
            "draftkings-racing-schedule",
            "draftkings-racing-tracks",
            "draftkings-team",
            "draftkings-teams"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("draftkings-casino-directory", new Operation("draftkings-casino-directory", "GET", "/draftkings/casino/directory", Map.of(), List.of("application/json")));
        operations.put("draftkings-casino-slots-guide", new Operation("draftkings-casino-slots-guide", "GET", "/draftkings/casino/slots-guide", Map.of(), List.of("application/json")));
        operations.put("draftkings-casino-slots-categories", new Operation("draftkings-casino-slots-categories", "GET", "/draftkings/casino/slots/categories", Map.of(), List.of("application/json")));
        operations.put("draftkings-casino-cleopatra-guide", new Operation("draftkings-casino-cleopatra-guide", "GET", "/draftkings/casino/slots/cleopatra-guide", Map.of(), List.of("application/json")));
        operations.put("draftkings-casino-wheel-of-fortune-guide", new Operation("draftkings-casino-wheel-of-fortune-guide", "GET", "/draftkings/casino/slots/wheel-of-fortune-guide", Map.of(), List.of("application/json")));
        operations.put("draftkings-dfs-glossary", new Operation("draftkings-dfs-glossary", "GET", "/draftkings/dfs/glossary", Map.of(), List.of("application/json")));
        operations.put("draftkings-dfs-guide", new Operation("draftkings-dfs-guide", "GET", "/draftkings/dfs/guide", Map.of(), List.of("application/json")));
        operations.put("draftkings-dfs-nfl-best-ball-featured-contests", new Operation("draftkings-dfs-nfl-best-ball-featured-contests", "GET", "/draftkings/dfs/nfl-best-ball/featured-contests", Map.of(), List.of("application/json")));
        operations.put("draftkings-dfs-rules-and-scoring", new Operation("draftkings-dfs-rules-and-scoring", "GET", "/draftkings/dfs/rules-and-scoring", Map.of(), List.of("application/json")));
        operations.put("draftkings-dfs-sports", new Operation("draftkings-dfs-sports", "GET", "/draftkings/dfs/sports", Map.of(), List.of("application/json")));
        operations.put("draftkings-pick6-rules", new Operation("draftkings-pick6-rules", "GET", "/draftkings/pick6/rules", Map.of(), List.of("application/json")));
        operations.put("draftkings-pick6-rule-page", new Operation("draftkings-pick6-rule-page", "GET", "/draftkings/pick6/rules/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of("nfl", "nba", "nhl", "pga-full-tournament", "pga-single-round", "mlb", "wnba", "nascar", "cfb", "cbb", "soccer", "valorant", "miscellaneous", "league-of-legends", "counter-strike", "call-of-duty", "nfl-season-long", "nba-season-long"), "csv"))), List.of("application/json")));
        operations.put("draftkings-pick6-sports", new Operation("draftkings-pick6-sports", "GET", "/draftkings/pick6/sports", Map.of(), List.of("application/json")));
        operations.put("draftkings-predictions-availability", new Operation("draftkings-predictions-availability", "GET", "/draftkings/predictions/availability", Map.of(), List.of("application/json")));
        operations.put("draftkings-predictions-categories", new Operation("draftkings-predictions-categories", "GET", "/draftkings/predictions/categories", Map.of(), List.of("application/json")));
        operations.put("draftkings-predictions-rules", new Operation("draftkings-predictions-rules", "GET", "/draftkings/predictions/rules", Map.of(), List.of("application/json")));
        operations.put("draftkings-racing-race-info", new Operation("draftkings-racing-race-info", "GET", "/draftkings/racing/race/{race_id}", Map.ofEntries(Map.entry("race_id", new Param("race_id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("draftkings-racing-schedule", new Operation("draftkings-racing-schedule", "GET", "/draftkings/racing/schedule", Map.of(), List.of("application/json")));
        operations.put("draftkings-racing-tracks", new Operation("draftkings-racing-tracks", "GET", "/draftkings/racing/tracks", Map.of(), List.of("application/json")));
        operations.put("draftkings-event", new Operation("draftkings-event", "GET", "/draftkings/sportsbook/event", Map.ofEntries(Map.entry("event_id", new Param("event_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("draftkings-event-context", new Operation("draftkings-event-context", "GET", "/draftkings/sportsbook/event-context", Map.ofEntries(Map.entry("event_id", new Param("event_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("draftkings-event-markets", new Operation("draftkings-event-markets", "GET", "/draftkings/sportsbook/event-markets", Map.ofEntries(Map.entry("event_id", new Param("event_id", "query", true, "string", List.of(), "csv")), Map.entry("subcategory_id", new Param("subcategory_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("draftkings-featured-leagues", new Operation("draftkings-featured-leagues", "GET", "/draftkings/sportsbook/featured-leagues", Map.of(), List.of("application/json")));
        operations.put("draftkings-futures", new Operation("draftkings-futures", "GET", "/draftkings/sportsbook/futures", Map.ofEntries(Map.entry("league_id", new Param("league_id", "query", true, "string", List.of(), "csv")), Map.entry("subcategory_id", new Param("subcategory_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("draftkings-league-events", new Operation("draftkings-league-events", "GET", "/draftkings/sportsbook/league-events", Map.ofEntries(Map.entry("league_id", new Param("league_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("draftkings-leagues", new Operation("draftkings-leagues", "GET", "/draftkings/sportsbook/leagues", Map.of(), List.of("application/json")));
        operations.put("draftkings-live", new Operation("draftkings-live", "GET", "/draftkings/sportsbook/live", Map.of(), List.of("application/json")));
        operations.put("draftkings-odds", new Operation("draftkings-odds", "GET", "/draftkings/sportsbook/odds", Map.ofEntries(Map.entry("league_id", new Param("league_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("draftkings-quick-links", new Operation("draftkings-quick-links", "GET", "/draftkings/sportsbook/quick-links", Map.of(), List.of("application/json")));
        operations.put("draftkings-team", new Operation("draftkings-team", "GET", "/draftkings/sportsbook/team", Map.ofEntries(Map.entry("team_id", new Param("team_id", "query", true, "string", List.of(), "csv")), Map.entry("sport", new Param("sport", "query", true, "string", List.of("football", "hockey", "basketball", "baseball"), "csv")), Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("draftkings-teams", new Operation("draftkings-teams", "GET", "/draftkings/sportsbook/teams", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nhl", "nba", "cbb", "mlb", "cfb"), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown DraftKings operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object casinoDirectory(Map<String, ?> params) { return request("draftkings-casino-directory", params); }
    public Object casinoSlotsGuide(Map<String, ?> params) { return request("draftkings-casino-slots-guide", params); }
    public Object casinoSlotsCategories(Map<String, ?> params) { return request("draftkings-casino-slots-categories", params); }
    public Object casinoCleopatraGuide(Map<String, ?> params) { return request("draftkings-casino-cleopatra-guide", params); }
    public Object casinoWheelOfFortuneGuide(Map<String, ?> params) { return request("draftkings-casino-wheel-of-fortune-guide", params); }
    public Object dfsGlossary(Map<String, ?> params) { return request("draftkings-dfs-glossary", params); }
    public Object dfsGuide(Map<String, ?> params) { return request("draftkings-dfs-guide", params); }
    public Object dfsNflBestBallFeaturedContests(Map<String, ?> params) { return request("draftkings-dfs-nfl-best-ball-featured-contests", params); }
    public Object dfsRulesAndScoring(Map<String, ?> params) { return request("draftkings-dfs-rules-and-scoring", params); }
    public Object dfsSports(Map<String, ?> params) { return request("draftkings-dfs-sports", params); }
    public Object pick6Rules(Map<String, ?> params) { return request("draftkings-pick6-rules", params); }
    public Object pick6RulePage(Map<String, ?> params) { return request("draftkings-pick6-rule-page", params); }
    public Object pick6Sports(Map<String, ?> params) { return request("draftkings-pick6-sports", params); }
    public Object predictionsAvailability(Map<String, ?> params) { return request("draftkings-predictions-availability", params); }
    public Object predictionsCategories(Map<String, ?> params) { return request("draftkings-predictions-categories", params); }
    public Object predictionsRules(Map<String, ?> params) { return request("draftkings-predictions-rules", params); }
    public Object racingRaceInfo(Map<String, ?> params) { return request("draftkings-racing-race-info", params); }
    public Object racingSchedule(Map<String, ?> params) { return request("draftkings-racing-schedule", params); }
    public Object racingTracks(Map<String, ?> params) { return request("draftkings-racing-tracks", params); }
    public Object event(Map<String, ?> params) { return request("draftkings-event", params); }
    public Object eventContext(Map<String, ?> params) { return request("draftkings-event-context", params); }
    public Object eventMarkets(Map<String, ?> params) { return request("draftkings-event-markets", params); }
    public Object featuredLeagues(Map<String, ?> params) { return request("draftkings-featured-leagues", params); }
    public Object futures(Map<String, ?> params) { return request("draftkings-futures", params); }
    public Object leagueEvents(Map<String, ?> params) { return request("draftkings-league-events", params); }
    public Object leagues(Map<String, ?> params) { return request("draftkings-leagues", params); }
    public Object live(Map<String, ?> params) { return request("draftkings-live", params); }
    public Object odds(Map<String, ?> params) { return request("draftkings-odds", params); }
    public Object quickLinks(Map<String, ?> params) { return request("draftkings-quick-links", params); }
    public Object team(Map<String, ?> params) { return request("draftkings-team", params); }
    public Object teams(Map<String, ?> params) { return request("draftkings-teams", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
