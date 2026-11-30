# Bolivia department maps

These country maps accompany the English guides for first trips, choosing a season and selecting accommodation. The colours follow the administrative boundaries of La Paz, Potosí and Chuquisaca. Santa Cruz is marked as an international gateway. A single department can span several climates.

The site validator requires an English guide to be published before it accepts an area map in the runtime directory. These guides are at the writing stage. A later authorised release can restore each file at its matching path.

| Prepared file | Runtime path |
| --- | --- |
| `first-trip-bolivia.json` | `content/bolivia/areamaps/first-trip-bolivia.json` |
| `best-time-bolivia.json` | `content/bolivia/areamaps/best-time-bolivia.json` |
| `where-to-stay-bolivia.json` | `content/bolivia/areamaps/where-to-stay-bolivia.json` |

To regenerate the maps, run `python3 tools/area_map_build.py docs/research/area-maps/regions-bolivia.json` with Shapely installed. The builder reads Natural Earth admin-1 and the checked OpenStreetMap feature IDs and coordinates in the spec. Six departments remain uncoloured. Run `python3 tools/area_map_preview.py bolivia best-time-bolivia en de --mobile` to review labels at full size and 390 px. [Map specification](../regions-bolivia.json)
