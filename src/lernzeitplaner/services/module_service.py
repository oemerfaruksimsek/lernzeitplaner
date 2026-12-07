"""Service für Use Case UC-01.

Module: module_service.py
Description: Use Case UC-01 „Modul verwalten“ (REQ-01 bis REQ-05).
Author: Ömer-Faruk Simsek (KI-gestützt, siehe docs/ki-nutzung.md)
Created on: 2026-12-07
"""

from __future__ import annotations

from lernzeitplaner.domain.errors import ConflictError, NotFoundError
from lernzeitplaner.domain.models import Module
from lernzeitplaner.repository.interfaces import ModuleRepository


class ModuleService:
    """
    Legt Module an, listet und löscht sie.

    Parameters:
    - modules: Repository für Module (per Dependency Injection).
    """

    def __init__(self, modules: ModuleRepository) -> None:
        """Speichert die übergebene Abhängigkeit."""
        self._modules = modules

    def create_module(self, name: str, ects: int) -> Module:
        """
        Legt ein Modul an (REQ-01 bis REQ-03).

        Parameters:
        - name: Modulname.
        - ects: ECTS-Punkte.

        Returns:
        - Das gespeicherte Modul mit ID.

        Raises:
        - ValidationError: Name leer oder ECTS ungültig.
        - ConflictError: Ein Modul mit diesem Namen existiert.
        """
        module = Module(name, ects)
        if self._modules.get_by_name(module.name) is not None:
            raise ConflictError(f"Modul „{module.name}“ existiert bereits.")
        return self._modules.add(module)

    def list_modules(self) -> list[Module]:
        """Alle Module in Anlagereihenfolge (REQ-04)."""
        return self._modules.list_all()

    def delete_module(self, module_id: int) -> None:
        """
        Löscht ein Modul samt Prüfung und Lerneinheiten (REQ-05).

        Raises:
        - NotFoundError: Das Modul existiert nicht.
        """
        if not self._modules.delete(module_id):
            raise NotFoundError(f"Modul {module_id} nicht gefunden.")
