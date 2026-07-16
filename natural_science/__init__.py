"""Entity model of the natural sciences and their relationship to mathematics."""

from .base import NaturalScience
from .biology import Biology
from .chemistry import Chemistry
from .mathematics import Mathematics
from .physics import Physics

__all__ = ["NaturalScience", "Physics", "Chemistry", "Biology", "Mathematics"]
