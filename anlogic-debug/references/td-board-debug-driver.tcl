# Minimal TD board bring-up template.
# Edit placeholders before use.

set bit_file "<PROJECT_ROOT>/output/top.bit"
set phy_db "<PROJECT_ROOT>/top_Runs/phy_1/top_pr.db"
set chip_name "ph1_35p"
set total_dev 1
set cur_dev 1

# 1) Probe cable visibility.
connect_cable -allink

# 2) Optional: read JTAG chain or target device id.
# read_device_id -level 1 -total $total_dev

# 3) Optional: perform volatile download first.
# download -bit $bit_file -chip $chip_name -total_dev $total_dev -cur_dev $cur_dev

# 4) Load implementation database for online debug.
# import_db $phy_db

# 5) Configure ChipWatcher when the design already contains watcher artifacts.
# setup_debugger . -bit top.bit
# config_chipwatcher cw/compiled.cwc -dir .
# report_cwc_status

# 6) Optional post-download probes.
# read_pvt -chip $chip_name -sensor 0 -type temp -total_dev $total_dev -cur_dev $cur_dev
# JTAG_REG_ACCESS -r -addr 0x0 -chip $chip_name

exit