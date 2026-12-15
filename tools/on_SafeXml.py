# -*- coding: utf-8 -*-
"""
/***************************************************************************
 opeNoise

 Safe XML parsing helper.

 The plugin only parses XML files shipped inside its own folder
 (settings and CNOSSOS parameter tables), never user-supplied or
 remote XML. defusedxml is used when available; otherwise the standard
 library parser is used, which on Python >= 3.7.1 does not resolve
 external entities and, with expat >= 2.4.1, is protected against
 entity-expansion ("billion laughs") attacks.
 ***************************************************************************/

/***************************************************************************
 *                                                                         *
 *   This program is free software; you can redistribute it and/or modify  *
 *   it under the terms of the GNU General Public License as published by  *
 *   the Free Software Foundation; either version 2 of the License, or     *
 *   (at your option) any later version.                                   *
 *                                                                         *
 ***************************************************************************/
"""

try:
    from defusedxml.ElementTree import parse as _parse
except ImportError:
    # Fallback: only local, plugin-owned XML files are parsed.
    from xml.etree.ElementTree import parse as _parse  # nosec B405


def parse(source):
    """Parse a local XML file and return an ElementTree instance."""
    return _parse(source)  # nosec B314
