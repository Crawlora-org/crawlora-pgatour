package net.crawlora.pgatour;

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

/** Client for the PGA TOUR endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 31;
    public static final List<String> OPERATION_IDS = List.of(
            "pgatour-cup-options",
            "pgatour-cup-standings",
            "pgatour-cups",
            "pgatour-hole-by-hole",
            "pgatour-leaderboard",
            "pgatour-player",
            "pgatour-player-career",
            "pgatour-player-results",
            "pgatour-player-stats",
            "pgatour-players",
            "pgatour-priority-rankings",
            "pgatour-record-stat",
            "pgatour-records",
            "pgatour-schedule",
            "pgatour-schedule-seasons",
            "pgatour-scorecard",
            "pgatour-scorecard-stats",
            "pgatour-shot-details",
            "pgatour-signature-standings",
            "pgatour-stat-detail",
            "pgatour-stat-options",
            "pgatour-stats",
            "pgatour-tournament-broadcast",
            "pgatour-tournament-course-stats",
            "pgatour-tournament-field",
            "pgatour-tournament-leaderboard",
            "pgatour-tournament-links",
            "pgatour-tournament-overview",
            "pgatour-tournament-past-results",
            "pgatour-tournament-tee-times",
            "pgatour-tournament-weather"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("pgatour-cups", new Operation("pgatour-cups", "GET", "/pgatour/cups", Map.of(), List.of("application/json")));
        operations.put("pgatour-cup-standings", new Operation("pgatour-cup-standings", "GET", "/pgatour/cups/{cup_id}", Map.ofEntries(Map.entry("cup_id", new Param("cup_id", "path", true, "string", List.of(), "csv")), Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv")), Map.entry("query_type", new Param("query_type", "query", false, "string", List.of("THROUGH_EVENT", "EVENT_ONLY"), "csv")), Map.entry("tournament_id", new Param("tournament_id", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-cup-options", new Operation("pgatour-cup-options", "GET", "/pgatour/cups/{cup_id}/options", Map.ofEntries(Map.entry("cup_id", new Param("cup_id", "path", true, "string", List.of(), "csv")), Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-hole-by-hole", new Operation("pgatour-hole-by-hole", "GET", "/pgatour/hole-by-hole", Map.ofEntries(Map.entry("tournament_id", new Param("tournament_id", "query", true, "string", List.of(), "csv")), Map.entry("round", new Param("round", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-leaderboard", new Operation("pgatour-leaderboard", "GET", "/pgatour/leaderboard", Map.ofEntries(Map.entry("tour", new Param("tour", "query", false, "string", List.of("R", "S", "H", "Y"), "csv"))), List.of("application/json")));
        operations.put("pgatour-players", new Operation("pgatour-players", "GET", "/pgatour/players", Map.ofEntries(Map.entry("tour", new Param("tour", "query", false, "string", List.of("R", "S", "H", "Y"), "csv"))), List.of("application/json")));
        operations.put("pgatour-player", new Operation("pgatour-player", "GET", "/pgatour/players/{player_id}", Map.ofEntries(Map.entry("player_id", new Param("player_id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-player-career", new Operation("pgatour-player-career", "GET", "/pgatour/players/{player_id}/career", Map.ofEntries(Map.entry("player_id", new Param("player_id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-player-results", new Operation("pgatour-player-results", "GET", "/pgatour/players/{player_id}/results", Map.ofEntries(Map.entry("player_id", new Param("player_id", "path", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("season", "tournament", "course", "majors", "career"), "csv")), Map.entry("tour", new Param("tour", "query", false, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "string", List.of(), "csv")), Map.entry("tournament_id", new Param("tournament_id", "query", false, "string", List.of(), "csv")), Map.entry("course_id", new Param("course_id", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-player-stats", new Operation("pgatour-player-stats", "GET", "/pgatour/players/{player_id}/stats", Map.ofEntries(Map.entry("player_id", new Param("player_id", "path", true, "string", List.of(), "csv")), Map.entry("tour", new Param("tour", "query", false, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-priority-rankings", new Operation("pgatour-priority-rankings", "GET", "/pgatour/priority-rankings", Map.ofEntries(Map.entry("tour", new Param("tour", "query", false, "string", List.of("R", "S", "H", "Y"), "csv")), Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-records", new Operation("pgatour-records", "GET", "/pgatour/records", Map.of(), List.of("application/json")));
        operations.put("pgatour-record-stat", new Operation("pgatour-record-stat", "GET", "/pgatour/records/{record_id}", Map.ofEntries(Map.entry("record_id", new Param("record_id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-schedule", new Operation("pgatour-schedule", "GET", "/pgatour/schedule", Map.ofEntries(Map.entry("tour", new Param("tour", "query", false, "string", List.of("R", "S", "H", "Y"), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-schedule-seasons", new Operation("pgatour-schedule-seasons", "GET", "/pgatour/schedule/seasons", Map.ofEntries(Map.entry("tour", new Param("tour", "query", false, "string", List.of("R", "S", "H", "Y"), "csv"))), List.of("application/json")));
        operations.put("pgatour-scorecard", new Operation("pgatour-scorecard", "GET", "/pgatour/scorecard", Map.ofEntries(Map.entry("tournament_id", new Param("tournament_id", "query", true, "string", List.of(), "csv")), Map.entry("player_id", new Param("player_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-scorecard-stats", new Operation("pgatour-scorecard-stats", "GET", "/pgatour/scorecard-stats", Map.ofEntries(Map.entry("tournament_id", new Param("tournament_id", "query", true, "string", List.of(), "csv")), Map.entry("player_id", new Param("player_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-shot-details", new Operation("pgatour-shot-details", "GET", "/pgatour/shot-details", Map.ofEntries(Map.entry("tournament_id", new Param("tournament_id", "query", true, "string", List.of(), "csv")), Map.entry("player_id", new Param("player_id", "query", true, "string", List.of(), "csv")), Map.entry("round", new Param("round", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-signature-standings", new Operation("pgatour-signature-standings", "GET", "/pgatour/signature-standings", Map.of(), List.of("application/json")));
        operations.put("pgatour-stats", new Operation("pgatour-stats", "GET", "/pgatour/stats", Map.ofEntries(Map.entry("tour", new Param("tour", "query", false, "string", List.of("R", "S", "H", "Y"), "csv"))), List.of("application/json")));
        operations.put("pgatour-stat-detail", new Operation("pgatour-stat-detail", "GET", "/pgatour/stats/{stat_id}", Map.ofEntries(Map.entry("stat_id", new Param("stat_id", "path", true, "string", List.of(), "csv")), Map.entry("tour", new Param("tour", "query", false, "string", List.of("R", "S", "H", "Y"), "csv")), Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv")), Map.entry("query_type", new Param("query_type", "query", false, "string", List.of("THROUGH_EVENT", "EVENT_ONLY"), "csv")), Map.entry("tournament_id", new Param("tournament_id", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-stat-options", new Operation("pgatour-stat-options", "GET", "/pgatour/stats/{stat_id}/options", Map.ofEntries(Map.entry("stat_id", new Param("stat_id", "path", true, "string", List.of(), "csv")), Map.entry("tour", new Param("tour", "query", false, "string", List.of("R", "S", "H", "Y"), "csv")), Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-tournament-leaderboard", new Operation("pgatour-tournament-leaderboard", "GET", "/pgatour/tournament-leaderboard", Map.ofEntries(Map.entry("tournament_id", new Param("tournament_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-tournament-links", new Operation("pgatour-tournament-links", "GET", "/pgatour/tournament-links", Map.of(), List.of("application/json")));
        operations.put("pgatour-tournament-broadcast", new Operation("pgatour-tournament-broadcast", "GET", "/pgatour/tournaments/{year}/{slug}/{id}/broadcast", Map.ofEntries(Map.entry("year", new Param("year", "path", true, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-tournament-course-stats", new Operation("pgatour-tournament-course-stats", "GET", "/pgatour/tournaments/{year}/{slug}/{id}/course-stats", Map.ofEntries(Map.entry("year", new Param("year", "path", true, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-tournament-field", new Operation("pgatour-tournament-field", "GET", "/pgatour/tournaments/{year}/{slug}/{id}/field", Map.ofEntries(Map.entry("year", new Param("year", "path", true, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-tournament-overview", new Operation("pgatour-tournament-overview", "GET", "/pgatour/tournaments/{year}/{slug}/{id}/overview", Map.ofEntries(Map.entry("year", new Param("year", "path", true, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-tournament-past-results", new Operation("pgatour-tournament-past-results", "GET", "/pgatour/tournaments/{year}/{slug}/{id}/past-results", Map.ofEntries(Map.entry("year", new Param("year", "path", true, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-tournament-tee-times", new Operation("pgatour-tournament-tee-times", "GET", "/pgatour/tournaments/{year}/{slug}/{id}/tee-times", Map.ofEntries(Map.entry("year", new Param("year", "path", true, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pgatour-tournament-weather", new Operation("pgatour-tournament-weather", "GET", "/pgatour/tournaments/{year}/{slug}/{id}/weather", Map.ofEntries(Map.entry("year", new Param("year", "path", true, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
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
        if (operation == null) throw new IllegalArgumentException("unknown PGA TOUR operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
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
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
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

    public Object cups(Map<String, ?> params) { return request("pgatour-cups", params); }
    public Object cupStandings(Map<String, ?> params) { return request("pgatour-cup-standings", params); }
    public Object cupOptions(Map<String, ?> params) { return request("pgatour-cup-options", params); }
    public Object holeByHole(Map<String, ?> params) { return request("pgatour-hole-by-hole", params); }
    public Object leaderboard(Map<String, ?> params) { return request("pgatour-leaderboard", params); }
    public Object players(Map<String, ?> params) { return request("pgatour-players", params); }
    public Object player(Map<String, ?> params) { return request("pgatour-player", params); }
    public Object playerCareer(Map<String, ?> params) { return request("pgatour-player-career", params); }
    public Object playerResults(Map<String, ?> params) { return request("pgatour-player-results", params); }
    public Object playerStats(Map<String, ?> params) { return request("pgatour-player-stats", params); }
    public Object priorityRankings(Map<String, ?> params) { return request("pgatour-priority-rankings", params); }
    public Object records(Map<String, ?> params) { return request("pgatour-records", params); }
    public Object recordStat(Map<String, ?> params) { return request("pgatour-record-stat", params); }
    public Object schedule(Map<String, ?> params) { return request("pgatour-schedule", params); }
    public Object scheduleSeasons(Map<String, ?> params) { return request("pgatour-schedule-seasons", params); }
    public Object scorecard(Map<String, ?> params) { return request("pgatour-scorecard", params); }
    public Object scorecardStats(Map<String, ?> params) { return request("pgatour-scorecard-stats", params); }
    public Object shotDetails(Map<String, ?> params) { return request("pgatour-shot-details", params); }
    public Object signatureStandings(Map<String, ?> params) { return request("pgatour-signature-standings", params); }
    public Object stats(Map<String, ?> params) { return request("pgatour-stats", params); }
    public Object statDetail(Map<String, ?> params) { return request("pgatour-stat-detail", params); }
    public Object statOptions(Map<String, ?> params) { return request("pgatour-stat-options", params); }
    public Object tournamentLeaderboard(Map<String, ?> params) { return request("pgatour-tournament-leaderboard", params); }
    public Object tournamentLinks(Map<String, ?> params) { return request("pgatour-tournament-links", params); }
    public Object tournamentBroadcast(Map<String, ?> params) { return request("pgatour-tournament-broadcast", params); }
    public Object tournamentCourseStats(Map<String, ?> params) { return request("pgatour-tournament-course-stats", params); }
    public Object tournamentField(Map<String, ?> params) { return request("pgatour-tournament-field", params); }
    public Object tournamentOverview(Map<String, ?> params) { return request("pgatour-tournament-overview", params); }
    public Object tournamentPastResults(Map<String, ?> params) { return request("pgatour-tournament-past-results", params); }
    public Object tournamentTeeTimes(Map<String, ?> params) { return request("pgatour-tournament-tee-times", params); }
    public Object tournamentWeather(Map<String, ?> params) { return request("pgatour-tournament-weather", params); }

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
