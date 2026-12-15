"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class PGATourClient(CrawloraClient):
    """Synchronous PGA TOUR API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-pgatour-python/0.1.0')
        super().__init__(*args, **kwargs)

    def cups(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-cups', params, response_type=response_type, timeout=timeout, headers=headers)

    def cup_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-cup-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    def cup_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-cup-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def hole_by_hole(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-hole-by-hole', params, response_type=response_type, timeout=timeout, headers=headers)

    def leaderboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-leaderboard', params, response_type=response_type, timeout=timeout, headers=headers)

    def players(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-players', params, response_type=response_type, timeout=timeout, headers=headers)

    def player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-player', params, response_type=response_type, timeout=timeout, headers=headers)

    def player_career(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-player-career', params, response_type=response_type, timeout=timeout, headers=headers)

    def player_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-player-results', params, response_type=response_type, timeout=timeout, headers=headers)

    def player_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-player-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def priority_rankings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-priority-rankings', params, response_type=response_type, timeout=timeout, headers=headers)

    def records(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-records', params, response_type=response_type, timeout=timeout, headers=headers)

    def record_stat(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-record-stat', params, response_type=response_type, timeout=timeout, headers=headers)

    def schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def schedule_seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-schedule-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    def scorecard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-scorecard', params, response_type=response_type, timeout=timeout, headers=headers)

    def scorecard_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-scorecard-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def shot_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-shot-details', params, response_type=response_type, timeout=timeout, headers=headers)

    def signature_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-signature-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    def stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def stat_detail(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-stat-detail', params, response_type=response_type, timeout=timeout, headers=headers)

    def stat_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-stat-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_leaderboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-tournament-leaderboard', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_links(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-tournament-links', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_broadcast(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-tournament-broadcast', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_course_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-tournament-course-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_field(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-tournament-field', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_overview(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-tournament-overview', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_past_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-tournament-past-results', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_tee_times(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-tournament-tee-times', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_weather(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pgatour-tournament-weather', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncPGATourClient(AsyncCrawloraClient):
    """Asynchronous PGA TOUR API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-pgatour-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def cups(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-cups', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cup_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-cup-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cup_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-cup-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hole_by_hole(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-hole-by-hole', params, response_type=response_type, timeout=timeout, headers=headers)

    async def leaderboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-leaderboard', params, response_type=response_type, timeout=timeout, headers=headers)

    async def players(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-players', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-player', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player_career(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-player-career', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-player-results', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-player-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def priority_rankings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-priority-rankings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def records(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-records', params, response_type=response_type, timeout=timeout, headers=headers)

    async def record_stat(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-record-stat', params, response_type=response_type, timeout=timeout, headers=headers)

    async def schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def schedule_seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-schedule-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    async def scorecard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-scorecard', params, response_type=response_type, timeout=timeout, headers=headers)

    async def scorecard_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-scorecard-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def shot_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-shot-details', params, response_type=response_type, timeout=timeout, headers=headers)

    async def signature_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-signature-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def stat_detail(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-stat-detail', params, response_type=response_type, timeout=timeout, headers=headers)

    async def stat_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-stat-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_leaderboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-tournament-leaderboard', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_links(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-tournament-links', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_broadcast(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-tournament-broadcast', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_course_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-tournament-course-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_field(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-tournament-field', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_overview(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-tournament-overview', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_past_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-tournament-past-results', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_tee_times(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-tournament-tee-times', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_weather(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pgatour-tournament-weather', params, response_type=response_type, timeout=timeout, headers=headers)
