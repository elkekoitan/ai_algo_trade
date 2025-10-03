import sys
from unittest.mock import MagicMock, patch, AsyncMock

# Create a mock for the MetaTrader5 module before it's imported by the app
sys.modules['MetaTrader5'] = MagicMock()

import pytest
from fastapi.testclient import TestClient

from backend.main import app

@pytest.mark.asyncio
async def test_get_market_tick_direct_bug():
    """
    Tests the /api/v1/market/tick_direct/{symbol} endpoint for the bug
    where 'last' price is incorrectly reported as 'ask' price.
    """
    mock_tick_data = {
        "ask": 12345.6,
        "bid": 12340.0,
        "last": 12342.0,  # Different from "ask"
        "volume": 10.0,
        "time": 1672531200
    }

    # Patch the UnifiedTradingEngine class in the backend.main module
    with patch('backend.main.UnifiedTradingEngine') as MockTradingEngine:
        # Configure the mock instance that will be created inside the lifespan manager
        mock_engine_instance = MockTradingEngine.return_value
        mock_engine_instance.connected = True

        # Make the start and stop methods async mocks
        mock_engine_instance.start = AsyncMock()
        mock_engine_instance.stop = AsyncMock()

        # The mt5_service is an attribute of the engine instance
        mock_mt5_service = AsyncMock()
        mock_mt5_service.get_symbol_tick.return_value = mock_tick_data
        mock_engine_instance.mt5_service = mock_mt5_service

        # The lifespan manager will run when TestClient is created,
        # and it will use our patched UnifiedTradingEngine.
        with TestClient(app) as client:
            response = client.get("/api/v1/market/tick_direct/BTCUSD")

            assert response.status_code == 200
            response_data = response.json()

            # This assertion should now pass
            assert response_data["last"] == mock_tick_data["last"]
            assert response_data["last"] != response_data["ask"]
            assert response_data["ask"] == mock_tick_data["ask"]
            assert response_data["bid"] == mock_tick_data["bid"]
            assert response_data["symbol"] == "BTCUSD"
