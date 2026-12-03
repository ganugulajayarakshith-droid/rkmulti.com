"""Phase 3 (M61-M64) persistence-aware service layer.

Each service wraps the pure domain modules in ``modules/`` with SQLAlchemy
repositories from ``core.repositories``, so the FastAPI routers can expose
durable CRUD while keeping all business rules in the domain layer.
"""

from core.services.consolidated_analytics import ConsolidatedAnalyticsService  # noqa: F401
from core.services.exceptions import ConflictError, NotFoundError, ServiceError  # noqa: F401
from core.services.franchise_finance import FranchiseFinanceService  # noqa: F401
from core.services.governance_compliance import GovernanceComplianceService  # noqa: F401
from core.services.restaurant_management import RestaurantManagementService  # noqa: F401
from core.services.territory_management import TerritoryManagementService  # noqa: F401
