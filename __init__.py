"""Jina Reader backend for Hermes' web_search and web_extract tools."""

from hermes_sdk import Plugin

from .provider import JinaWebSearchProvider

plugin = Plugin()
plugin.provider(JinaWebSearchProvider)
