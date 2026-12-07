"""Fachliche Fehlerklassen.

Module: errors.py
Description: Fachliche Fehlerklassen. Die Präsentationsschicht übersetzt
    sie in eine Meldungszeile ohne Stacktrace (NFR-02).
Author: Ömer-Faruk Simsek (KI-gestützt, siehe docs/ki-nutzung.md)
Created on: 2026-12-07
"""


class LernzeitplanerError(Exception):
    """Basisklasse aller fachlichen Fehler des Lernzeitplaners."""


class ValidationError(LernzeitplanerError):
    """Eine Eingabe verletzt eine fachliche Regel."""


class NotFoundError(LernzeitplanerError):
    """Ein referenziertes Objekt (z. B. ein Modul) existiert nicht."""


class ConflictError(LernzeitplanerError):
    """Die Aktion widerspricht vorhandenen Daten (z. B. Duplikat)."""


class StorageError(LernzeitplanerError):
    """Die Datenbankdatei kann nicht geöffnet werden (BUG-04)."""
