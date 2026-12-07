"""Komponententests ModuleService (TC-06, TC-06b, TC-07)."""

from lernzeitplaner.domain.errors import ConflictError, NotFoundError
from tests.component.base import ServiceTestCase


class TestModuleService(ServiceTestCase):
    def test_tc06_duplicate_name_rejected(self):
        self.modules.create_module("SE", 5)
        with self.assertRaisesRegex(ConflictError, "existiert bereits"):
            self.modules.create_module(" SE ", 5)
        self.assertEqual(len(self.modules.list_modules()), 1)

    def test_tc06b_duplicate_check_ignores_case(self):
        """Regressionstest BUG-01 (Issue #6)."""
        self.modules.create_module("SE", 5)
        with self.assertRaises(ConflictError):
            self.modules.create_module("se", 5)

    def test_tc07_delete(self):
        module = self.modules.create_module("SE", 5)
        self.modules.delete_module(module.id)
        self.assertEqual(self.modules.list_modules(), [])
        with self.assertRaisesRegex(NotFoundError, "nicht gefunden"):
            self.modules.delete_module(module.id)
