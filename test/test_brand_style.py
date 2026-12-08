import unittest
from unittest.mock import Mock, patch

from gdo.base.ModuleLoader import ModuleLoader
from gdo.base.Render import Mode
from gdo.icon_fa.IconFA import IconFA


class BrandStyleTest(unittest.TestCase):
    def test_brand_icons_use_brand_font(self):
        with patch('gdo.icon_fa.IconFA.t', return_value='icon'):
            for icon in ('youtube', 'whatsapp'):
                with self.subTest(icon=icon):
                    self.assertIn(f'fab fa-{icon}', IconFA.display_icon_html(icon, Mode.render_html))

    def test_other_icons_use_configured_style(self):
        loader = ModuleLoader()
        module = Mock()
        module.cfg_fa_style.return_value = 'far'
        with patch('gdo.icon_fa.IconFA.t', return_value='icon'), \
             patch.object(ModuleLoader, 'instance', return_value=loader), \
             patch.object(loader, 'get_module', return_value=module) as get_module:
            self.assertIn('far fa-user', IconFA.display_icon_html('user', Mode.render_html))
            get_module.assert_called_once_with('icon_fa')

    def test_missing_module_uses_solid_style(self):
        with patch('gdo.icon_fa.IconFA.t', return_value='icon'), \
             patch.object(ModuleLoader, 'instance', return_value=ModuleLoader()):
            self.assertIn('fas fa-user', IconFA.display_icon_html('user', Mode.render_html))
