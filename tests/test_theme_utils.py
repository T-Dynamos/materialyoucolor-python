from materialyoucolor.utils.theme_utils import CustomColor, theme_from_source_color

BLUE = 0xFF0000FF
GREEN = 0xFF3B4920


def test_theme_of_blue():
    theme = theme_from_source_color(BLUE)
    assert theme.source == BLUE
    assert theme.schemes["light"].primary == 0xFF343DFF
    assert theme.schemes["light"].tertiary == 0xFF78536B
    assert theme.schemes["dark"].primary == 0xFFBEC2FF
    assert theme.schemes["dark"].tertiary == 0xFFE8B9D5
    assert theme.palettes["primary"].tone(40) == 0xFF343DFF
    assert theme.custom_colors == []


def test_custom_colors():
    blended, unchanged = theme_from_source_color(
        BLUE,
        [CustomColor(GREEN, "blended", True), CustomColor(GREEN, "unchanged", False)],
    ).custom_colors

    assert blended.value == 0xFF304B2A
    assert blended.light.color == 0xFF2E6B27
    assert blended.light.on_color == 0xFFFFFFFF
    assert blended.light.color_container == 0xFFAFF49F
    assert blended.light.on_color_container == 0xFF002201

    assert unchanged.value == GREEN
    assert unchanged.dark.color == 0xFFB0D36D
    assert unchanged.dark.on_color == 0xFF243600
    assert unchanged.dark.color_container == 0xFF364E00
    assert unchanged.dark.on_color_container == 0xFFCBEF86
