b = part("body")
# RYQ0021A maximum package body; U_SYS has no body in the released STEP.
body_x = param("regulator_body_x", 5.1)
body_y = param("regulator_body_y", 3.1)
body_h = param("regulator_body_height", 1.0)
regulator = Pos(18.5, 41.75, b.board_top + body_h / 2) * Box(body_x, body_y, body_h)
regulator.color = srgb("#414148")
publish("regulator_envelope", regulator, "U_SYS 主稳压器 · 最大封装包络", role="reference")