# Example Themes

This gallery contains a collection of code snippets together with their corresponding output, illustrating different colors themes in Manim and example objects.

## Catppuccin Latte Theme

```{eval-rst}
.. manim:: CatppucinLattePreview
    :save_last_frame:
    
    
    import manim
    from manim import *
    
    from manim_themes.manim_theme import apply_theme
    from manim_themes.theme_preview import theme_preview
    
    
    class CatppucinLattePreview(Scene):
    
        def setup(self):
            theme = "Catppuccin Latte"
            apply_theme(manim_scene=self, theme_name=theme)
    
    
    
        def construct(self):
            my_theme_preview = theme_preview()
            self.add(my_theme_preview)
    
    
    if __name__ == '__main__':
        import os
        from pathlib import Path
    
        FLAGS = "-pqm -s"
        SCENE = "CatppucinLattePreview"
    
        file_path = Path(__file__).resolve()
        os.system(f"manim {Path(__file__).resolve()} {SCENE} {FLAGS}")
    

```
## Catppuccin Mocha Theme

```{eval-rst}
.. manim:: CatppucinMochaPreview
    :save_last_frame:
    
    
    import manim
    from manim import *
    
    from manim_themes.manim_theme import apply_theme
    from manim_themes.theme_preview import theme_preview
    
    
    class CatppucinMochaPreview(Scene):
    
        def setup(self):
            theme = "Catppuccin Mocha"
            apply_theme(manim_scene=self, theme_name=theme)
    
    
    
        def construct(self):
            my_theme_preview = theme_preview()
            self.add(my_theme_preview)
    
    
    if __name__ == '__main__':
        import os
        from pathlib import Path
    
        FLAGS = "-pqm -s"
        SCENE = "CatppucinMochaPreview"
    
        file_path = Path(__file__).resolve()
        os.system(f"manim {Path(__file__).resolve()} {SCENE} {FLAGS}")
    

```

## Tokyo Night

```{eval-rst}
.. manim:: TokyonightPreview
    :save_last_frame:
    
    
    import manim
    from manim import *
    
    from manim_themes.manim_theme import apply_theme
    from manim_themes.theme_preview import theme_preview
    
    
    class TokyonightPreview(Scene):
    
        def setup(self):
            theme = "TokyoNight"
            apply_theme(manim_scene=self, theme_name=theme)
    
    
        def construct(self):
            my_theme_preview = theme_preview()
            self.add(my_theme_preview)
    
    
    if __name__ == '__main__':
        import os
        from pathlib import Path
    
        FLAGS = "-pqm -s"
        SCENE = "TokyonightPreview"
    
        file_path = Path(__file__).resolve()
        os.system(f"manim {Path(__file__).resolve()} {SCENE} {FLAGS}")
    
    

```

## Tokyo Night Day

```{eval-rst}
.. manim:: TokyonightDayPreview
    :save_last_frame:
    
    import manim as m
    
    from manim_themes.manim_theme import apply_theme
    from manim_themes.theme_preview import theme_preview
    
    
    class TokyonightDayPreview(m.Scene):
    
        def setup(self):
            theme = "TokyoNight Day"
            apply_theme(manim_scene=self, theme_name=theme, light_theme=True)
            # You might want to set the default font and color for text here
            m.Text.set_default(font="Courier New", color=m.WHITE)
    
    
        def construct(self):
            my_theme_preview = theme_preview()
            self.add(my_theme_preview)
    
    
    if __name__ == '__main__':
        import os
        from pathlib import Path
    
        FLAGS = "-pqm -s"
        SCENE = "TokyonightDayPreview"
    
        file_path = Path(__file__).resolve()
        os.system(f"manim {Path(__file__).resolve()} {SCENE} {FLAGS}")
    

```

## Material Design

```{eval-rst}
.. manim:: MaterialDesignColorsPreview
    :save_last_frame:
    
    
    import manim as m
    
    from manim_themes.manim_theme import apply_theme
    from manim_themes.theme_preview import theme_preview
    
    
    class MaterialDesignColorsPreview(m.Scene):
    
        def setup(self):
            theme = "Material Design Colors"
            apply_theme(manim_scene=self, theme_name=theme, light_theme=True)
            # You might want to set the default font and color for text here
            m.Text.set_default(font="Courier New", color=m.WHITE)
    
    
        def construct(self):
            my_theme_preview = theme_preview()
            self.add(my_theme_preview)
    
    
    if __name__ == '__main__':
        import os
        from pathlib import Path
    
        FLAGS = "-pqm -s"
        SCENE = "MaterialDesignColorsPreview"
    
        file_path = Path(__file__).resolve()
        os.system(f"manim {Path(__file__).resolve()} {SCENE} {FLAGS}")
    

```

## Theme Previews

```{eval-rst}
.. manim:: ThemeCarousel
    
   
    import manim as m
    import random
    
    from manim_themes.manim_theme import apply_theme
    from manim_themes.theme_preview import theme_preview
    
    
    class ThemeCarousel(m.Scene):
    
    
        def construct(self):
            themes = [
                "0x96f",
                "3024 Day",
                "3024 Night",
                "Blue Dolphin",
                "CGA",
                "Cutie Pro",
                "Django Reborn Again",
                "Django Smooth",
                "Ghostty Default Style Dark",
                "Nvim Dark",
                "Nvim Light",
                "Pale Night Hc",
                "Retro Legends",
                "Shades Of Purple",
                "Sleepy Hollow",
                "Aardvark Blue",
                "Abernathy",
                "Adventure",
                "Adventure Time",
                "Adwaita",
                "Adwaita Dark",
                "Afterglow",
                "Alabaster",
                "Alien Blood",
                "Andromeda",
                "Apple System Colors",
                "Apple System Colors Light",
                "Arcoiris",
                "Ardoise",
                "Argonaut",
                "Arthur",
                "Atelier Sulphurpool",
                "Atom",
                "Atom One Dark",
                "Front End Delight",
                "Aura",
                "Aurora",
                "Ayu",
                "Ayu Light",
                "Ayu Mirage",
                "Banana Blueberry",
                "Batman",
                "Belafonte Day",
                "Belafonte Night",
                "Birds Of Paradise",
                "Blazer",
                "Blue Matrix",
                "Blue Berry Pie",
                "Bluloco Dark",
                "Bluloco Light",
                "Borland",
                "Breeze",
                "Bright Lights",
                "Broadcast",
                "Brogrammer",
                "C64",
                "Calamity",
                "Catppuccin Frappe",
                "Catppuccin Latte",
                "Catppuccin Macchiato",
                "Catppuccin Mocha",
                "ENCOM",
                "Chalk",
                "Chalkboard",
                "Challenger Deep",
                "Chester",
                "Ciapre",
                "Citruszest",
                "CLRS",
                "Cobalt2",
                "Cobalt Neon",
                "Cobalt Next",
                "Cobalt Next Dark",
                "Cobalt Next Minimal",
                "Crayon Pony Fish",
                "Cyberdyne",
                "Cyberpunk",
                "Cyberpunk Scarlet Protocol",
                "Dark Modern",
                "Dark Pastel",
                "Dark+",
                "Darkermatrix",
                "Darkmatrix",
                "Darkside",
                "Dayfox",
                "Deep",
                "Desert",
                "Detuned",
                "Dimidium",
                "Dimmed Monokai",
                "Django",
                "Doom One",
                "Doom Peacock",
                "Dot Gov",
                "Dracula",
                "Dracula+",
                "Duckbones",
                "Duotone Dark",
                "Earthsong",
                "Electron Highlighter",
                "Elegant",
                "Elemental",
                "Elementary",
                "Embark",
                "Embers Dark",
                "Terafox",
                "Espresso",
                "Espresso Libre",
                "Everblush",
                "Everforest Dark Hard",
                "Fahrenheit",
                "Fairyfloss",
                "Farmhouse Dark",
                "Farmhouse Light",
                "Fideloper",
                "Firefly Traditional",
                "Firewatch",
                "Fish Tank",
                "Flat",
                "Flatland",
                "Flexoki Dark",
                "Flexoki Light",
                "Floraverse",
                "Firefox Dev",
                "Framer",
                "Fun Forrest",
                "Galaxy",
                "Galizur",
                "GitLab Dark",
                "GitLab Dark Grey",
                "GitLab Light",
                "GitHub",
                "GitHub Dark Colorblind",
                "GitHub Dark Default",
                "GitHub Dark Dimmed",
                "GitHub Dark High Contrast",
                "GitHub Light Colorblind",
                "GitHub Light Default",
                "GitHub Light High Contrast",
                "GitHub Dark",
                "Glacier",
                "Grape",
                "Grass",
                "Grey Green",
                "Gruber Darker",
                "Gruvbox Dark",
                "Gruvbox Dark Hard",
                "Gruvbox Light",
                "Gruvbox Light Hard",
                "Gruvbox Material",
                "Guezwhoz",
                "Hacktober",
                "Hardcore",
                "Harper",
                "Havn Daggry",
                "Havn Skumring",
                "Forest Blue",
                "HaX0R Gr33N",
                "HaX0R R3D",
                "Heeler",
                "Highway",
                "Hipster Green",
                "Hivacruz",
                "Homebrew",
                "Hopscotch",
                "Hopscotch.256",
                "Horizon",
                "Horizon Bright",
                "Hurtado",
                "Hybrid",
                "IC Green PPL",
                "IC Orange PPL",
                "Iceberg Dark",
                "Iceberg Light",
                "Idea",
                "Idle Toes",
                "IR Black",
                "IRIX Console",
                "IRIX Terminal",
                "iTerm2 Dark Background",
                "iTerm2 Default",
                "iTerm2 Light Background",
                "iTerm2 Pastel Dark Background",
                "iTerm2 Smoooooth",
                "iTerm2 Solarized Dark",
                "iTerm2 Solarized Light",
                "iTerm2 Tango Dark",
                "iTerm2 Tango Light",
                "Jackie Brown",
                "Japanesque",
                "Jellybeans",
                "JetBrains Darcula",
                "Jubi",
                "Kanagawa Dragon",
                "Kanagawa Wave",
                "Kanagawabones",
                "Kibble",
                "Kolorit",
                "Konsolas",
                "Kurokula",
                "Lab Fox",
                "Laser",
                "Later This Evening",
                "Lavandula",
                "Liquid Carbon",
                "Liquid Carbon Transparent",
                "Lovelace",
                "Man Page",
                "Mariana",
                "Material",
                "Material Dark",
                "Material Darker",
                "Material Design Colors",
                "Material Ocean",
                "Mathias",
                "Matrix",
                "Medallion",
                "Melange Dark",
                "Melange Light",
                "Mellifluous",
                "Mellow",
                "Miasma",
                "Midnight In Mojave",
                "Mirage",
                "Misterioso",
                "Molokai",
                "Mona Lisa",
                "Apple Classic",
                "Sonokai",
                "Nord Light",
                "Monokai Classic",
                "Monokai Pro",
                "Monokai Pro Light",
                "Monokai Pro Light Sun",
                "Monokai Pro Machine",
                "Monokai Pro Octagon",
                "Monokai Pro Ristretto",
                "Monokai Pro Spectrum",
                "Monokai Remastered",
                "Monokai Soda",
                "Monokai Vivid",
                "N0Tch2K",
                "Neobones Dark",
                "Neobones Light",
                "Neon",
                "Neopolitan",
                "Neutron",
                "Night Owlish Light",
                "Nightfox",
                "Night Lion V1",
                "Night Lion V2",
                "Niji",
                "Nocturnal Winter",
                "Nord",
                "Nord Wave",
                "Xcode Light hc",
                "Novel",
                "Obsidian",
                "Ocean",
                "Oceanic Material",
                "Oceanic Next",
                "Ollie",
                "One Half Dark",
                "One Half Light",
                "Operator Mono Dark",
                "Overnight Slumber",
                "Oxocarbon",
                "Pandora",
                "Paraiso Dark",
                "Paul Millr",
                "Pencil Dark",
                "Pencil Light",
                "Peppermint",
                "Piatto Light",
                "Pnevma",
                "Popping And Locking",
                "Primary",
                "Pro",
                "Pro Light",
                "Purple Rain",
                "Purplepeter",
                "Rapture",
                "Raycast Dark",
                "Raycast Light",
                "Rebecca",
                "Red Alert",
                "Red Planet",
                "Red Sands",
                "Relaxed",
                "Retro",
                "Rippedcasts",
                "Rose Pine",
                "Rose Pine Dawn",
                "Rose Pine Moon",
                "Rouge 2",
                "Royal",
                "Ryuuko",
                "Sakura",
                "Scarlet Protocol",
                "Sea Shells",
                "Seafoam Pastel",
                "Seoulbones Dark",
                "Seoulbones Light",
                "Seti",
                "Shaman",
                "Slate",
                "Smyck",
                "Snazzy",
                "Snazzy Soft",
                "Soft Server",
                "Solarized Osaka Night",
                "Solarized Darcula",
                "Solarized Dark Higher Contrast",
                "Solarized Dark Patched",
                "Spacegray",
                "Spacedust",
                "Spacegray Bright",
                "Spacegray Eighties",
                "Spacegray Eighties Dull",
                "Spiderman",
                "Spring",
                "Square",
                "Squirrelsong Dark",
                "Srcery",
                "Starlight",
                "Sublette",
                "Subliminal",
                "Sugarplum",
                "Sundried",
                "Symfonic",
                "Synthwave",
                "Synthwave Everything",
                "Synthwave Alpha",
                "Tango Adapted",
                "Tango Half Adapted",
                "Teerb",
                "Terminal Basic",
                "Terminal Basic Dark",
                "Thayer Bright",
                "The Hulk",
                "Tinacious Design Dark",
                "Tinacious Design Light",
                "TokyoNight",
                "TokyoNight Day",
                "TokyoNight Moon",
                "TokyoNight Night",
                "TokyoNight Storm",
                "Tomorrow",
                "Tomorrow Night",
                "Tomorrow Night Blue",
                "Tomorrow Night Bright",
                "Tomorrow Night Burns",
                "Tomorrow Night Eighties",
                "Toy Chest",
                "Treehouse",
                "Twilight",
                "Ubuntu",
                "Ultra Violent",
                "Ultra Dark",
                "Under The Sea",
                "Unikitty",
                "Urple",
                "Vaughn",
                "Vesper",
                "Vibrant Ink",
                "Vimbones",
                "Violet Dark",
                "Violet Light",
                "Warm Neon",
                "Wez",
                "Whimsy",
                "Wild Cherry",
                "Wilmersdorf",
                "Wombat",
                "Wryan",
                "Xcode Dark",
                "Xcode Dark hc",
                "Xcode Light",
                "Atom One Light",
                "Xcode WWDC",
                "Zenbones",
                "Zenbones Dark",
                "Zenburn",
                "Zenburned",
                "Zenwritten Dark",
                "Zenwritten Light",
            ]
            random.shuffle(themes)
            # get a random sample of 20 themes from the list
            # every time the docs are built, a different set of themes is shown :)
            for theme in themes[:20]:
                apply_theme(manim_scene=self, theme_name=theme, light_theme=True)
    
                theme_preview_group = theme_preview()
                theme_preview_group.shift(m.DOWN * 0.5)
    
                theme_label = m.Text(
                    text=theme,
                    font="Courier New",
                )
                theme_label.to_edge(m.UP,buff=0.5)
    
                self.add(theme_preview_group)
                self.add(theme_label)
    
                self.wait(0.5)
    
                self.remove(theme_preview_group)
                self.remove(theme_label)
    
    
    
    if __name__ == '__main__':
        import os
        from pathlib import Path
    
        FLAGS = "-pqm"
        SCENE = "ThemeCarousel"
    
        file_path = Path(__file__).resolve()
        os.system(f"manim {Path(__file__).resolve()} {SCENE} {FLAGS}")
    

```

