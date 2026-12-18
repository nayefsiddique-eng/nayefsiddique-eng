#!/usr/bin/env bash
# Prepare pure monochrome terminal sandbox for charmbracelet/vhs
set -euo pipefail

SANDBOX="/tmp/obsidian-console"
rm -rf "$SANDBOX"
mkdir -p "$SANDBOX"

cat > "$SANDBOX/identity" <<'EOF'
#!/usr/bin/env bash
printf "Mohammed Nayef Siddique  |  Security Engineering & Applied Research\n"
printf "B.E. Computer Science & Engineering (IoT)  |  Chair, IEEE-CS Branch\n"
EOF
chmod +x "$SANDBOX/identity"

cat > "$SANDBOX/domains" <<'EOF'
#!/usr/bin/env bash
printf "Cyber Deception (CMARL) · Cloud & SIEM (ATT&CK / OCSF) · AI & PQC\n"
EOF
chmod +x "$SANDBOX/domains"

cat > "$SANDBOX/verify" <<'EOF'
#!/usr/bin/env bash
printf "PRAETOR        122.83s mean dwell (7.17x static) · 68.35 intel pts\n"
printf "CLOUDSENTINEL  17 AWS rules across 5 services · 72/72 pytest\n"
printf "CYBER RANGE    36 assets (6 enclaves) · 0.915 F1 · 0.0057%% FPR\n"
printf "VOXGUARD / PQC 0.9310 degraded ROC-AUC · NIST FIPS 203 ML-KEM\n"
EOF
chmod +x "$SANDBOX/verify"
