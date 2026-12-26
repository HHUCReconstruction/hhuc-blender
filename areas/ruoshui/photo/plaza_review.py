"""Finish the lawn, paths and the dry fountain as one site in local P coordinates."""
rs_previous = T,collection
T = P
group("235 | 若水广场 · 旱喷、步道与旗台")
run_part("materials_square")
run_part("court_stone")
run_part("dry_fountain")
run_part("wind_flag")
run_part("summer_lawn")
run_part("grove_edge")
T,collection = rs_previous
