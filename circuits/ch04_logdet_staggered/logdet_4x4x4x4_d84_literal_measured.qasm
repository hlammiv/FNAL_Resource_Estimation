OPENQASM 3.0;
include "stdgates.inc";
bit[1] m;
bit[4] c;
qubit[8] site;
qubit[4] col;
qubit[1] flag;
qubit[1] sig;
qubit[3] work;
qubit[1] had;
h had[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], sig[0];
cx sig[0], site[1];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], col[2]; }
if (c[0]) { x sig[0]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], sig[0];
cx sig[0], site[3];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], col[2]; }
if (c[0]) { x sig[0]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], sig[0];
cx sig[0], site[5];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], col[2]; }
if (c[0]) { x sig[0]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], sig[0];
cx sig[0], site[7];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], col[2]; }
if (c[0]) { x sig[0]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], sig[0];
cx sig[0], site[1];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], col[2]; }
if (c[0]) { x sig[0]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], sig[0];
cx sig[0], site[3];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], col[2]; }
if (c[0]) { x sig[0]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], sig[0];
cx sig[0], site[5];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], col[2]; }
if (c[0]) { x sig[0]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], sig[0];
cx sig[0], site[7];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], col[2]; }
if (c[0]) { x sig[0]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5710642448448446) sig[0];
cx had[0], sig[0];
rz(1.5710642448448446) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.570422926747769) sig[0];
cx had[0], sig[0];
rz(1.570422926747769) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.571232002080869) sig[0];
cx had[0], sig[0];
rz(1.571232002080869) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5702956440103222) sig[0];
cx had[0], sig[0];
rz(1.5702956440103222) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5713680677243422) sig[0];
cx had[0], sig[0];
rz(1.5713680677243422) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5701466674368465) sig[0];
cx had[0], sig[0];
rz(1.5701466674368465) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.571531678261307) sig[0];
cx had[0], sig[0];
rz(1.571531678261307) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.569966499451878) sig[0];
cx had[0], sig[0];
rz(1.569966499451878) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5717298267056288) sig[0];
cx had[0], sig[0];
rz(1.5717298267056288) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5697487336285398) sig[0];
cx had[0], sig[0];
rz(1.5697487336285398) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5719694897200265) sig[0];
cx had[0], sig[0];
rz(1.5719694897200265) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5694853203784795) sig[0];
cx had[0], sig[0];
rz(1.5694853203784795) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5722590391251652) sig[0];
cx had[0], sig[0];
rz(1.5722590391251652) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5691669465346214) sig[0];
cx had[0], sig[0];
rz(1.5691669465346214) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.572609211732674) sig[0];
cx had[0], sig[0];
rz(1.572609211732674) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5687811730708905) sig[0];
cx had[0], sig[0];
rz(1.5687811730708905) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.573034346905538) sig[0];
cx had[0], sig[0];
rz(1.573034346905538) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5683122210944722) sig[0];
cx had[0], sig[0];
rz(1.5683122210944722) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5735527601498118) sig[0];
cx had[0], sig[0];
rz(1.5735527601498118) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5677382350550175) sig[0];
cx had[0], sig[0];
rz(1.5677382350550175) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5741899152186338) sig[0];
cx had[0], sig[0];
rz(1.5741899152186338) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5670293197910876) sig[0];
cx had[0], sig[0];
rz(1.5670293197910876) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5749811085237937) sig[0];
cx had[0], sig[0];
rz(1.5749811085237937) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.566142781375639) sig[0];
cx had[0], sig[0];
rz(1.566142781375639) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5759782769785025) sig[0];
cx had[0], sig[0];
rz(1.5759782769785025) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5650157005846026) sig[0];
cx had[0], sig[0];
rz(1.5650157005846026) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.577259745272472) sig[0];
cx had[0], sig[0];
rz(1.577259745272472) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5635493280752781) sig[0];
cx had[0], sig[0];
rz(1.5635493280752781) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5789506528628294) sig[0];
cx had[0], sig[0];
rz(1.5789506528628294) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5615814299176725) sig[0];
cx had[0], sig[0];
rz(1.5615814299176725) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5812656088302433) sig[0];
cx had[0], sig[0];
rz(1.5812656088302433) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5588224035938998) sig[0];
cx had[0], sig[0];
rz(1.5588224035938998) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.584606197670988) sig[0];
cx had[0], sig[0];
rz(1.584606197670988) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5546981234208745) sig[0];
cx had[0], sig[0];
rz(1.5546981234208745) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5898246639334372) sig[0];
cx had[0], sig[0];
rz(1.5898246639334372) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.547880771731629) sig[0];
cx had[0], sig[0];
rz(1.547880771731629) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5991197655190081) sig[0];
cx had[0], sig[0];
rz(1.5991197655190081) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5344188485124963) sig[0];
cx had[0], sig[0];
rz(1.5344188485124963) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.620490421686787) sig[0];
cx had[0], sig[0];
rz(1.620490421686787) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.4947026770403289) sig[0];
cx had[0], sig[0];
rz(1.4947026770403289) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.7250084907110885) sig[0];
cx had[0], sig[0];
rz(1.7250084907110885) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.88002675484472) sig[0];
cx had[0], sig[0];
rz(1.88002675484472) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.7250084907110885) sig[0];
cx had[0], sig[0];
rz(1.7250084907110885) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.4947026770403289) sig[0];
cx had[0], sig[0];
rz(1.4947026770403289) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.620490421686787) sig[0];
cx had[0], sig[0];
rz(1.620490421686787) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5344188485124963) sig[0];
cx had[0], sig[0];
rz(1.5344188485124963) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5991197655190081) sig[0];
cx had[0], sig[0];
rz(1.5991197655190081) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.547880771731629) sig[0];
cx had[0], sig[0];
rz(1.547880771731629) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5898246639334372) sig[0];
cx had[0], sig[0];
rz(1.5898246639334372) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5546981234208745) sig[0];
cx had[0], sig[0];
rz(1.5546981234208745) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.584606197670988) sig[0];
cx had[0], sig[0];
rz(1.584606197670988) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5588224035938998) sig[0];
cx had[0], sig[0];
rz(1.5588224035938998) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5812656088302433) sig[0];
cx had[0], sig[0];
rz(1.5812656088302433) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5615814299176725) sig[0];
cx had[0], sig[0];
rz(1.5615814299176725) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5789506528628294) sig[0];
cx had[0], sig[0];
rz(1.5789506528628294) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5635493280752781) sig[0];
cx had[0], sig[0];
rz(1.5635493280752781) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.577259745272472) sig[0];
cx had[0], sig[0];
rz(1.577259745272472) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5650157005846026) sig[0];
cx had[0], sig[0];
rz(1.5650157005846026) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5759782769785025) sig[0];
cx had[0], sig[0];
rz(1.5759782769785025) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.566142781375639) sig[0];
cx had[0], sig[0];
rz(1.566142781375639) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5749811085237937) sig[0];
cx had[0], sig[0];
rz(1.5749811085237937) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5670293197910876) sig[0];
cx had[0], sig[0];
rz(1.5670293197910876) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5741899152186338) sig[0];
cx had[0], sig[0];
rz(1.5741899152186338) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5677382350550175) sig[0];
cx had[0], sig[0];
rz(1.5677382350550175) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5735527601498118) sig[0];
cx had[0], sig[0];
rz(1.5735527601498118) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5683122210944722) sig[0];
cx had[0], sig[0];
rz(1.5683122210944722) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.573034346905538) sig[0];
cx had[0], sig[0];
rz(1.573034346905538) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5687811730708905) sig[0];
cx had[0], sig[0];
rz(1.5687811730708905) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.572609211732674) sig[0];
cx had[0], sig[0];
rz(1.572609211732674) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5691669465346214) sig[0];
cx had[0], sig[0];
rz(1.5691669465346214) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5722590391251652) sig[0];
cx had[0], sig[0];
rz(1.5722590391251652) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5694853203784795) sig[0];
cx had[0], sig[0];
rz(1.5694853203784795) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5719694897200265) sig[0];
cx had[0], sig[0];
rz(1.5719694897200265) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5697487336285398) sig[0];
cx had[0], sig[0];
rz(1.5697487336285398) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5717298267056288) sig[0];
cx had[0], sig[0];
rz(1.5717298267056288) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.569966499451878) sig[0];
cx had[0], sig[0];
rz(1.569966499451878) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.571531678261307) sig[0];
cx had[0], sig[0];
rz(1.571531678261307) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5701466674368465) sig[0];
cx had[0], sig[0];
rz(1.5701466674368465) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5713680677243422) sig[0];
cx had[0], sig[0];
rz(1.5713680677243422) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5702956440103222) sig[0];
cx had[0], sig[0];
rz(1.5702956440103222) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.571232002080869) sig[0];
cx had[0], sig[0];
rz(1.571232002080869) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.570422926747769) sig[0];
cx had[0], sig[0];
rz(1.570422926747769) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[0];
h col[1];
h col[2];
h col[3];
x col[3];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[3];
h col[0];
h col[1];
h col[2];
h col[3];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(-1.5710642448448446) sig[0];
cx had[0], sig[0];
rz(1.5710642448448446) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h col[3];
h col[2];
h col[1];
h col[0];
x col[3];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[7];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[5];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[1];
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[3];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[0];
ccx col[3], col[0], work[0];
ccx work[0], col[1], work[1];
ccx work[1], col[2], work[2];
cx work[2], site[1];
h work[2];
c[3] = measure work[2];
if (c[3]) { cz work[1], col[2]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz work[0], col[1]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[3], col[0]; }
if (c[1]) { x work[0]; }
x col[2];
x col[1];
x col[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(2.75427605270114) flag[0];
h flag[0];
s flag[0];
cx col[3], flag[0];
sdg flag[0];
h flag[0];
rz(-2.75427605270114) flag[0];
h flag[0];
s flag[0];
x col[3];
h col[3];
h col[2];
h col[1];
h col[0];
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
ccx col[0], col[1], work[0];
ccx col[2], col[3], work[1];
ccx flag[0], work[0], work[2];
ccx work[1], work[2], sig[0];
rz(0.002156477960188141) sig[0];
cx had[0], sig[0];
rz(-0.002156477960188141) sig[0];
cx had[0], sig[0];
h sig[0];
c[0] = measure sig[0];
if (c[0]) { cz work[1], work[2]; }
if (c[0]) { x sig[0]; }
h work[2];
c[3] = measure work[2];
if (c[3]) { cz flag[0], work[0]; }
if (c[3]) { x work[2]; }
h work[1];
c[2] = measure work[1];
if (c[2]) { cz col[2], col[3]; }
if (c[2]) { x work[1]; }
h work[0];
c[1] = measure work[0];
if (c[1]) { cz col[0], col[1]; }
if (c[1]) { x work[0]; }
x col[0];
x col[1];
x col[2];
x col[3];
x flag[0];
h had[0];
m[0] = measure had[0];
