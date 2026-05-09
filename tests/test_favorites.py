from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest

FAVORITES_MODULE_PATH = (
    Path(__file__).parents[1]
    / "custom_components"
    / "ha_hatch"
    / "favorites.py"
)
SPEC = spec_from_file_location("ha_hatch_favorites", FAVORITES_MODULE_PATH)
favorites = module_from_spec(SPEC)
SPEC.loader.exec_module(favorites)


class FavoriteHelperTest(unittest.TestCase):
    def test_favorite_scene_name_keeps_existing_name_by_default(self):
        self.assertEqual(
            favorites.favorite_scene_name("Ocean", 1, False),
            "Ocean",
        )

    def test_favorite_scene_name_can_include_preset_number(self):
        self.assertEqual(
            favorites.favorite_scene_name("Forest Lake", 2, True),
            "Preset 2 - Forest Lake",
        )

    def test_favorite_scene_attributes_include_preset_mapping(self):
        self.assertEqual(
            favorites.favorite_scene_attributes(
                {"id": 223167108, "displayOrder": 1},
                2,
            ),
            {
                "preset_number": 2,
                "hatch_favorite_id": 223167108,
                "hatch_display_order": 1,
            },
        )


if __name__ == "__main__":
    unittest.main()
