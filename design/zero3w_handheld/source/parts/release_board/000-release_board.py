# Keep the released geometry in its native frame. The assembly placement
# aligns the four mounting holes and the top pad plane with the enclosure.
board = asset("design/zero3w_handheld/source/assets/4b061ebb598b2194e6e88167bc18b7b2f66f550c0d5410d30e8e4aa4520c6a9a.step")
publish("released_upper_board", board, "上层基板总成 · e77531c4", role="reference")
slot_overlap = param("nominal_unmodelled_slot_length", 1.75)
fit("glass_tail", "released_upper_board", kind="nominal_contact", budget_mm=slot_overlap,
    budget_mm3=3.0, reason="屏幕尾线按名义插深进入 J_LCD。发布 STEP 将部分插槽建为实心，模型在此处重叠，实际锁紧和插深待试装。")