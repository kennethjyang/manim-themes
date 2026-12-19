# theme-application Specification

## Purpose

Defines the observable contract for theming ManimCE scenes with iTerm2 color schemes: what applying a theme changes in a scene, how theme files are fetched and cached, which Manim versions are supported, and how theme names are validated before use.

## Requirements

### Requirement: Apply theme to a scene

Applying a named theme to a scene SHALL override the foreground palette used by scenes (light/dark variants derived from the scheme's ANSI palette colors), set the scene's camera background to the theme's `Background Color`, and — unless default-constructor adjustment is skipped — set the default color of text and mobject constructors so new mobjects render with theme-consistent colors.

#### Scenario: Theme applied to a scene

- **GIVEN** a valid scene and a theme name that exists in the iTerm2-Color-Schemes repository
- **WHEN** the theme is applied to the scene
- **THEN** the scene's camera background equals the theme's `Background Color`
- **AND** the foreground palette constants are overridden with colors derived from the theme's ANSI palette
- **AND** default-constructor adjustments are applied

#### Scenario: Default-constructor adjustment skipped

- **GIVEN** a valid scene and theme name
- **WHEN** the theme is applied with default-constructor adjustment disabled
- **THEN** the camera background and palette overrides are still applied
- **AND** no mobject default colors are changed

### Requirement: Theme download and caching

The system SHALL fetch theme files from the allowlisted iTerm2-Color-Schemes raw content URL on first use, store them in the configured themes directory, and load from that directory on subsequent uses. When the cached file already exists, the system SHALL NOT access the network. If a theme cannot be fetched, the system SHALL raise a `FileNotFoundError` identifying the theme.

#### Scenario: First use downloads the theme

- **GIVEN** no cached file for the theme name
- **WHEN** the theme is applied
- **THEN** the theme file is downloaded from the allowlisted URL and stored in the themes directory
- **AND** the theme is applied from the stored file

#### Scenario: Cached theme skips the network

- **GIVEN** a cached theme file in the themes directory
- **WHEN** the theme is applied
- **THEN** no network request is made
- **AND** the theme is loaded from the cached file

#### Scenario: Unknown theme name

- **GIVEN** a theme name that does not exist in the upstream repository
- **WHEN** the theme is applied
- **THEN** a `FileNotFoundError` naming the theme is raised

### Requirement: Theme name validation

The system SHALL validate theme names before they are used to construct an outbound URL, rejecting names containing path separators, parent-directory references, or URL scheme characters, and SHALL only permit downloads from the allowlisted upstream host.

#### Scenario: Malicious theme name rejected

- **GIVEN** a theme name containing path traversal or URL control characters
- **WHEN** the theme is applied
- **THEN** the request is rejected before any network access

#### Scenario: Valid theme name accepted

- **GIVEN** a theme name consisting of ordinary filename characters
- **WHEN** the theme is applied
- **THEN** validation passes and the theme is fetched or loaded as usual

### Requirement: Supported Manim version range

The package SHALL declare compatibility with Manim Community `>=0.22,<0.30` (0.30.0a1 is a pre-release and is excluded) and SHALL apply themes successfully against installed ManimCE 0.22.x: all palette constants, background assignment, and default-constructor adjustments used by the implementation must remain valid for that range.

#### Scenario: Theme application against manim 0.22.x

- **GIVEN** manim 0.22.x installed in the environment
- **WHEN** a theme is applied to a scene
- **THEN** palette overrides, background assignment, and default-constructor adjustments complete without errors
