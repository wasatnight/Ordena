import json,tempfile,time,unittest
from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication
from ordena.ui import Window,HelpDialog
from ordena.settings import Settings
from ordena.i18n import tr

app=QApplication.instance() or QApplication([])
class GlassThemeTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.base=Path(self.temp.name)
        self.window=Window(self.base/'settings');self.window.show();app.processEvents()
    def tearDown(self):
        self.wait();self.window.close();self.temp.cleanup()
    def wait(self):
        end=time.monotonic()+30
        while self.window.task is not None and time.monotonic()<end:app.processEvents();QTest.qWait(10)
        self.assertIsNone(self.window.task)
    def populate(self):
        folder=self.base/'fixture';folder.mkdir();(folder/'one.jpg').write_bytes(b'x');(folder/'two.pdf').write_bytes(b'y')
        self.window.set_folder(str(folder));self.wait()
    def test_theme_toggle_preserves_plan_items_exclusions_and_destinations(self):
        self.populate();w=self.window;plan=w.plan;item=w.table.item(0,0);targets=[e.target for e in plan.entries]
        item.setCheckState(Qt.Unchecked);w.toggle_theme();app.processEvents()
        self.assertEqual(w.settings.appearance,'light');self.assertIs(w.plan,plan);self.assertIs(w.table.item(0,0),item)
        self.assertFalse(w.plan.entries[0].selected);self.assertEqual(targets,[e.target for e in w.plan.entries])
        w.toggle_theme();self.assertIs(w.table.item(0,0),item)
    def test_theme_preference_persists_alongside_spanish(self):
        w=self.window;w.language.setCurrentIndex(1);w.toggle_theme()
        settings=Settings(self.base/'settings');self.assertEqual((settings.appearance,settings.language),('light','es'))
    def test_legacy_settings_preserve_rules_folder_and_language(self):
        w=self.window;w.language.setCurrentIndex(1);w.settings.folder='example';w.save_settings()
        data=json.loads(w.settings.path.read_text());data.pop('appearance');w.settings.path.write_text(json.dumps(data))
        loaded=Settings(self.base/'settings');self.assertEqual(loaded.appearance,'dark');self.assertEqual(loaded.language,'es');self.assertEqual(loaded.folder,'example');self.assertEqual(len(loaded.rules),6)
    def test_invalid_theme_has_safe_default(self):
        w=self.window;w.save_settings();data=json.loads(w.settings.path.read_text());data['appearance']='invalid';w.settings.path.write_text(json.dumps(data))
        self.assertEqual(Settings(self.base/'settings').appearance,'dark')
    def test_empty_state_is_hidden_during_scan_and_shown_on_empty_folder(self):
        w=self.window;self.assertTrue(w.empty_state.isVisible());folder=self.base/'empty';folder.mkdir();w.set_folder(str(folder))
        self.assertFalse(w.empty_state.isVisible());self.wait();self.assertTrue(w.empty_state.isVisible());self.assertIn('Nothing',w.empty_title.text())
    def test_bilingual_theme_actions_and_help_use_current_palette(self):
        w=self.window
        for mode in ['dark','light']:
            w.settings.appearance=mode;w.apply_theme();w.language.setCurrentIndex(1)
            self.assertIn('Cambiar',w.theme_button.accessibleName())
            h=HelpDialog('es',w);self.assertIn('vacaciones.jpg',h.browser.toPlainText());h.close()
            self.assertGreaterEqual(w.theme_button.height(),36)
    def test_unknown_error_with_braces_is_plain_text(self):
        text='File error: C:/Temp/{folder}/settings.json';self.assertEqual(tr(text,'en'),text)

    def test_streamvox_fonts_and_palette_are_bundled(self):
        from PySide6.QtGui import QFontDatabase
        from ordena.theme import colors
        self.assertIn('Barlow',QFontDatabase.families())
        self.assertIn('Barlow Condensed',QFontDatabase.families())
        self.assertEqual(colors('dark')['background'],'#0b0a0e')
        self.assertEqual(colors('dark')['accent'],'#f995d2')
        self.assertEqual(self.window.brand.font().family(),'Barlow Condensed')
    def test_theme_button_click_changes_mode_without_losing_language(self):
        self.window.language.setCurrentIndex(1)
        QTest.mouseClick(self.window.theme_button,Qt.LeftButton);app.processEvents()
        self.assertEqual(self.window.settings.appearance,'light')
        self.assertEqual(self.window.settings.language,'es')
