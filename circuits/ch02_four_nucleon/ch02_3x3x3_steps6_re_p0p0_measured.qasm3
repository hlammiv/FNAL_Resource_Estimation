OPENQASM 3.0;
include "stdgates.inc";
bit[1] m;
bit[11] c;
qubit[24] pos;
qubit[11] work;
qubit[1] anc;
sdg pos[1];
h pos[1];
rz(1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
sdg pos[3];
h pos[3];
rz(1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
sdg pos[5];
h pos[5];
rz(1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
sdg pos[7];
h pos[7];
rz(1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
sdg pos[9];
h pos[9];
rz(1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
sdg pos[11];
h pos[11];
rz(1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
sdg pos[13];
h pos[13];
rz(1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
sdg pos[15];
h pos[15];
rz(1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
sdg pos[17];
h pos[17];
rz(1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
sdg pos[19];
h pos[19];
rz(1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
sdg pos[21];
h pos[21];
rz(1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
sdg pos[23];
h pos[23];
rz(1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
rz(0.2707886763050179) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.2707886763050179) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.2707886763050179) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.2707886763050179) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.2707886763050179) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
cx pos[12], pos[18];
x pos[18];
cx pos[13], pos[19];
x pos[19];
cx pos[14], pos[20];
x pos[20];
cx pos[15], pos[21];
x pos[21];
cx pos[16], pos[22];
x pos[22];
cx pos[17], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.2707886763050179) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[17], pos[23];
x pos[22];
cx pos[16], pos[22];
x pos[21];
cx pos[15], pos[21];
x pos[20];
cx pos[14], pos[20];
x pos[19];
cx pos[13], pos[19];
x pos[18];
cx pos[12], pos[18];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[12], work[5];
ccx work[5], pos[13], work[6];
ccx work[6], pos[14], work[7];
ccx work[7], pos[15], work[8];
ccx work[8], pos[16], work[9];
ccx work[9], pos[17], work[10];
rz(-0.35242549859525574) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[17]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[16]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[15]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[14]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[13]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[12]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.35242549859525574) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.35242549859525574) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.35242549859525574) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(-1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[0];
x pos[1];
rz(0.27599682043927004) pos[0];
rz(0.27599682043927004) pos[1];
cx pos[0], pos[1];
rz(-0.27599682043927004) pos[1];
cx pos[0], pos[1];
x pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(-1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[2];
x pos[3];
rz(0.27599682043927004) pos[2];
rz(0.27599682043927004) pos[3];
cx pos[2], pos[3];
rz(-0.27599682043927004) pos[3];
cx pos[2], pos[3];
x pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(-1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[4];
x pos[5];
rz(0.27599682043927004) pos[4];
rz(0.27599682043927004) pos[5];
cx pos[4], pos[5];
rz(-0.27599682043927004) pos[5];
cx pos[4], pos[5];
x pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(-1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[6];
x pos[7];
rz(0.27599682043927004) pos[6];
rz(0.27599682043927004) pos[7];
cx pos[6], pos[7];
rz(-0.27599682043927004) pos[7];
cx pos[6], pos[7];
x pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(-1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[8];
x pos[9];
rz(0.27599682043927004) pos[8];
rz(0.27599682043927004) pos[9];
cx pos[8], pos[9];
rz(-0.27599682043927004) pos[9];
cx pos[8], pos[9];
x pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(-1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[10];
x pos[11];
rz(0.27599682043927004) pos[10];
rz(0.27599682043927004) pos[11];
cx pos[10], pos[11];
rz(-0.27599682043927004) pos[11];
cx pos[10], pos[11];
x pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(-1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[12];
x pos[13];
rz(0.27599682043927004) pos[12];
rz(0.27599682043927004) pos[13];
cx pos[12], pos[13];
rz(-0.27599682043927004) pos[13];
cx pos[12], pos[13];
x pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(-1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[14];
x pos[15];
rz(0.27599682043927004) pos[14];
rz(0.27599682043927004) pos[15];
cx pos[14], pos[15];
rz(-0.27599682043927004) pos[15];
cx pos[14], pos[15];
x pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(-1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[16];
x pos[17];
rz(0.27599682043927004) pos[16];
rz(0.27599682043927004) pos[17];
cx pos[16], pos[17];
rz(-0.27599682043927004) pos[17];
cx pos[16], pos[17];
x pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(-1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[18];
x pos[19];
rz(0.27599682043927004) pos[18];
rz(0.27599682043927004) pos[19];
cx pos[18], pos[19];
rz(-0.27599682043927004) pos[19];
cx pos[18], pos[19];
x pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(-1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[20];
x pos[21];
rz(0.27599682043927004) pos[20];
rz(0.27599682043927004) pos[21];
cx pos[20], pos[21];
rz(-0.27599682043927004) pos[21];
cx pos[20], pos[21];
x pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(-1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[22];
x pos[23];
rz(0.27599682043927004) pos[22];
rz(0.27599682043927004) pos[23];
cx pos[22], pos[23];
rz(-0.27599682043927004) pos[23];
cx pos[22], pos[23];
x pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
rz(0.661798331975307) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.661798331975307) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.661798331975307) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.661798331975307) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.661798331975307) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
cx pos[12], pos[18];
x pos[18];
cx pos[13], pos[19];
x pos[19];
cx pos[14], pos[20];
x pos[20];
cx pos[15], pos[21];
x pos[21];
cx pos[16], pos[22];
x pos[22];
cx pos[17], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.661798331975307) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[17], pos[23];
x pos[22];
cx pos[16], pos[22];
x pos[21];
cx pos[15], pos[21];
x pos[20];
cx pos[14], pos[20];
x pos[19];
cx pos[13], pos[19];
x pos[18];
cx pos[12], pos[18];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[12], work[5];
ccx work[5], pos[13], work[6];
ccx work[6], pos[14], work[7];
ccx work[7], pos[15], work[8];
ccx work[8], pos[16], work[9];
ccx work[9], pos[17], work[10];
rz(-0.8613159541914868) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[17]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[16]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[15]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[14]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[13]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[12]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.8613159541914868) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.8613159541914868) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.8613159541914868) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(-1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[0];
x pos[1];
rz(0.27431866496593493) pos[0];
rz(0.27431866496593493) pos[1];
cx pos[0], pos[1];
rz(-0.27431866496593493) pos[1];
cx pos[0], pos[1];
x pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(-1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[2];
x pos[3];
rz(0.27431866496593493) pos[2];
rz(0.27431866496593493) pos[3];
cx pos[2], pos[3];
rz(-0.27431866496593493) pos[3];
cx pos[2], pos[3];
x pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(-1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[4];
x pos[5];
rz(0.27431866496593493) pos[4];
rz(0.27431866496593493) pos[5];
cx pos[4], pos[5];
rz(-0.27431866496593493) pos[5];
cx pos[4], pos[5];
x pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(-1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[6];
x pos[7];
rz(0.27431866496593493) pos[6];
rz(0.27431866496593493) pos[7];
cx pos[6], pos[7];
rz(-0.27431866496593493) pos[7];
cx pos[6], pos[7];
x pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(-1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[8];
x pos[9];
rz(0.27431866496593493) pos[8];
rz(0.27431866496593493) pos[9];
cx pos[8], pos[9];
rz(-0.27431866496593493) pos[9];
cx pos[8], pos[9];
x pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(-1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[10];
x pos[11];
rz(0.27431866496593493) pos[10];
rz(0.27431866496593493) pos[11];
cx pos[10], pos[11];
rz(-0.27431866496593493) pos[11];
cx pos[10], pos[11];
x pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(-1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[12];
x pos[13];
rz(0.27431866496593493) pos[12];
rz(0.27431866496593493) pos[13];
cx pos[12], pos[13];
rz(-0.27431866496593493) pos[13];
cx pos[12], pos[13];
x pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(-1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[14];
x pos[15];
rz(0.27431866496593493) pos[14];
rz(0.27431866496593493) pos[15];
cx pos[14], pos[15];
rz(-0.27431866496593493) pos[15];
cx pos[14], pos[15];
x pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(-1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[16];
x pos[17];
rz(0.27431866496593493) pos[16];
rz(0.27431866496593493) pos[17];
cx pos[16], pos[17];
rz(-0.27431866496593493) pos[17];
cx pos[16], pos[17];
x pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(-1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[18];
x pos[19];
rz(0.27431866496593493) pos[18];
rz(0.27431866496593493) pos[19];
cx pos[18], pos[19];
rz(-0.27431866496593493) pos[19];
cx pos[18], pos[19];
x pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(-1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[20];
x pos[21];
rz(0.27431866496593493) pos[20];
rz(0.27431866496593493) pos[21];
cx pos[20], pos[21];
rz(-0.27431866496593493) pos[21];
cx pos[20], pos[21];
x pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(-1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[22];
x pos[23];
rz(0.27431866496593493) pos[22];
rz(0.27431866496593493) pos[23];
cx pos[22], pos[23];
rz(-0.27431866496593493) pos[23];
cx pos[22], pos[23];
x pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
rz(0.9403147795374934) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.9403147795374934) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.9403147795374934) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.9403147795374934) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.9403147795374934) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
cx pos[12], pos[18];
x pos[18];
cx pos[13], pos[19];
x pos[19];
cx pos[14], pos[20];
x pos[20];
cx pos[15], pos[21];
x pos[21];
cx pos[16], pos[22];
x pos[22];
cx pos[17], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.9403147795374934) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[17], pos[23];
x pos[22];
cx pos[16], pos[22];
x pos[21];
cx pos[15], pos[21];
x pos[20];
cx pos[14], pos[20];
x pos[19];
cx pos[13], pos[19];
x pos[18];
cx pos[12], pos[18];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[12], work[5];
ccx work[5], pos[13], work[6];
ccx work[6], pos[14], work[7];
ccx work[7], pos[15], work[8];
ccx work[8], pos[16], work[9];
ccx work[9], pos[17], work[10];
rz(-1.2237989768881934) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[17]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[16]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[15]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[14]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[13]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[12]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.2237989768881934) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.2237989768881934) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.2237989768881934) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(-1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[0];
x pos[1];
rz(0.27100844596062934) pos[0];
rz(0.27100844596062934) pos[1];
cx pos[0], pos[1];
rz(-0.27100844596062934) pos[1];
cx pos[0], pos[1];
x pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(-1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[2];
x pos[3];
rz(0.27100844596062934) pos[2];
rz(0.27100844596062934) pos[3];
cx pos[2], pos[3];
rz(-0.27100844596062934) pos[3];
cx pos[2], pos[3];
x pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(-1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[4];
x pos[5];
rz(0.27100844596062934) pos[4];
rz(0.27100844596062934) pos[5];
cx pos[4], pos[5];
rz(-0.27100844596062934) pos[5];
cx pos[4], pos[5];
x pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(-1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[6];
x pos[7];
rz(0.27100844596062934) pos[6];
rz(0.27100844596062934) pos[7];
cx pos[6], pos[7];
rz(-0.27100844596062934) pos[7];
cx pos[6], pos[7];
x pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(-1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[8];
x pos[9];
rz(0.27100844596062934) pos[8];
rz(0.27100844596062934) pos[9];
cx pos[8], pos[9];
rz(-0.27100844596062934) pos[9];
cx pos[8], pos[9];
x pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(-1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[10];
x pos[11];
rz(0.27100844596062934) pos[10];
rz(0.27100844596062934) pos[11];
cx pos[10], pos[11];
rz(-0.27100844596062934) pos[11];
cx pos[10], pos[11];
x pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(-1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[12];
x pos[13];
rz(0.27100844596062934) pos[12];
rz(0.27100844596062934) pos[13];
cx pos[12], pos[13];
rz(-0.27100844596062934) pos[13];
cx pos[12], pos[13];
x pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(-1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[14];
x pos[15];
rz(0.27100844596062934) pos[14];
rz(0.27100844596062934) pos[15];
cx pos[14], pos[15];
rz(-0.27100844596062934) pos[15];
cx pos[14], pos[15];
x pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(-1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[16];
x pos[17];
rz(0.27100844596062934) pos[16];
rz(0.27100844596062934) pos[17];
cx pos[16], pos[17];
rz(-0.27100844596062934) pos[17];
cx pos[16], pos[17];
x pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(-1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[18];
x pos[19];
rz(0.27100844596062934) pos[18];
rz(0.27100844596062934) pos[19];
cx pos[18], pos[19];
rz(-0.27100844596062934) pos[19];
cx pos[18], pos[19];
x pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(-1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[20];
x pos[21];
rz(0.27100844596062934) pos[20];
rz(0.27100844596062934) pos[21];
cx pos[20], pos[21];
rz(-0.27100844596062934) pos[21];
cx pos[20], pos[21];
x pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(-1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[22];
x pos[23];
rz(0.27100844596062934) pos[22];
rz(0.27100844596062934) pos[23];
cx pos[22], pos[23];
rz(-0.27100844596062934) pos[23];
cx pos[22], pos[23];
x pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
rz(1.0947874543978828) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(1.0947874543978828) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(1.0947874543978828) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(1.0947874543978828) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(1.0947874543978828) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
cx pos[12], pos[18];
x pos[18];
cx pos[13], pos[19];
x pos[19];
cx pos[14], pos[20];
x pos[20];
cx pos[15], pos[21];
x pos[21];
cx pos[16], pos[22];
x pos[22];
cx pos[17], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(1.0947874543978828) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[17], pos[23];
x pos[22];
cx pos[16], pos[22];
x pos[21];
cx pos[15], pos[21];
x pos[20];
cx pos[14], pos[20];
x pos[19];
cx pos[13], pos[19];
x pos[18];
cx pos[12], pos[18];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[12], work[5];
ccx work[5], pos[13], work[6];
ccx work[6], pos[14], work[7];
ccx work[7], pos[15], work[8];
ccx work[8], pos[16], work[9];
ccx work[9], pos[17], work[10];
rz(-1.4248417612463322) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[17]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[16]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[15]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[14]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[13]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[12]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.4248417612463322) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.4248417612463322) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.4248417612463322) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(-1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[0];
x pos[1];
rz(0.26711565509118373) pos[0];
rz(0.26711565509118373) pos[1];
cx pos[0], pos[1];
rz(-0.26711565509118373) pos[1];
cx pos[0], pos[1];
x pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(-1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[2];
x pos[3];
rz(0.26711565509118373) pos[2];
rz(0.26711565509118373) pos[3];
cx pos[2], pos[3];
rz(-0.26711565509118373) pos[3];
cx pos[2], pos[3];
x pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(-1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[4];
x pos[5];
rz(0.26711565509118373) pos[4];
rz(0.26711565509118373) pos[5];
cx pos[4], pos[5];
rz(-0.26711565509118373) pos[5];
cx pos[4], pos[5];
x pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(-1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[6];
x pos[7];
rz(0.26711565509118373) pos[6];
rz(0.26711565509118373) pos[7];
cx pos[6], pos[7];
rz(-0.26711565509118373) pos[7];
cx pos[6], pos[7];
x pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(-1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[8];
x pos[9];
rz(0.26711565509118373) pos[8];
rz(0.26711565509118373) pos[9];
cx pos[8], pos[9];
rz(-0.26711565509118373) pos[9];
cx pos[8], pos[9];
x pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(-1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[10];
x pos[11];
rz(0.26711565509118373) pos[10];
rz(0.26711565509118373) pos[11];
cx pos[10], pos[11];
rz(-0.26711565509118373) pos[11];
cx pos[10], pos[11];
x pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(-1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[12];
x pos[13];
rz(0.26711565509118373) pos[12];
rz(0.26711565509118373) pos[13];
cx pos[12], pos[13];
rz(-0.26711565509118373) pos[13];
cx pos[12], pos[13];
x pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(-1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[14];
x pos[15];
rz(0.26711565509118373) pos[14];
rz(0.26711565509118373) pos[15];
cx pos[14], pos[15];
rz(-0.26711565509118373) pos[15];
cx pos[14], pos[15];
x pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(-1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[16];
x pos[17];
rz(0.26711565509118373) pos[16];
rz(0.26711565509118373) pos[17];
cx pos[16], pos[17];
rz(-0.26711565509118373) pos[17];
cx pos[16], pos[17];
x pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(-1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[18];
x pos[19];
rz(0.26711565509118373) pos[18];
rz(0.26711565509118373) pos[19];
cx pos[18], pos[19];
rz(-0.26711565509118373) pos[19];
cx pos[18], pos[19];
x pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(-1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[20];
x pos[21];
rz(0.26711565509118373) pos[20];
rz(0.26711565509118373) pos[21];
cx pos[20], pos[21];
rz(-0.26711565509118373) pos[21];
cx pos[20], pos[21];
x pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(-1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[22];
x pos[23];
rz(0.26711565509118373) pos[22];
rz(0.26711565509118373) pos[23];
cx pos[22], pos[23];
rz(-0.26711565509118373) pos[23];
cx pos[22], pos[23];
x pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
rz(1.1790724329346844) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(1.1790724329346844) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(1.1790724329346844) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(1.1790724329346844) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(1.1790724329346844) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
cx pos[12], pos[18];
x pos[18];
cx pos[13], pos[19];
x pos[19];
cx pos[14], pos[20];
x pos[20];
cx pos[15], pos[21];
x pos[21];
cx pos[16], pos[22];
x pos[22];
cx pos[17], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(1.1790724329346844) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[17], pos[23];
x pos[22];
cx pos[16], pos[22];
x pos[21];
cx pos[15], pos[21];
x pos[20];
cx pos[14], pos[20];
x pos[19];
cx pos[13], pos[19];
x pos[18];
cx pos[12], pos[18];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[12], work[5];
ccx work[5], pos[13], work[6];
ccx work[6], pos[14], work[7];
ccx work[7], pos[15], work[8];
ccx work[8], pos[16], work[9];
ccx work[9], pos[17], work[10];
rz(-1.5345368045924717) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[17]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[16]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[15]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[14]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[13]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[12]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.5345368045924717) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.5345368045924717) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.5345368045924717) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(-1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[0];
x pos[1];
rz(0.2570302284504399) pos[0];
rz(0.2570302284504399) pos[1];
cx pos[0], pos[1];
rz(-0.2570302284504399) pos[1];
cx pos[0], pos[1];
x pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(-1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[2];
x pos[3];
rz(0.2570302284504399) pos[2];
rz(0.2570302284504399) pos[3];
cx pos[2], pos[3];
rz(-0.2570302284504399) pos[3];
cx pos[2], pos[3];
x pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(-1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[4];
x pos[5];
rz(0.2570302284504399) pos[4];
rz(0.2570302284504399) pos[5];
cx pos[4], pos[5];
rz(-0.2570302284504399) pos[5];
cx pos[4], pos[5];
x pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(-1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[6];
x pos[7];
rz(0.2570302284504399) pos[6];
rz(0.2570302284504399) pos[7];
cx pos[6], pos[7];
rz(-0.2570302284504399) pos[7];
cx pos[6], pos[7];
x pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(-1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[8];
x pos[9];
rz(0.2570302284504399) pos[8];
rz(0.2570302284504399) pos[9];
cx pos[8], pos[9];
rz(-0.2570302284504399) pos[9];
cx pos[8], pos[9];
x pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(-1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[10];
x pos[11];
rz(0.2570302284504399) pos[10];
rz(0.2570302284504399) pos[11];
cx pos[10], pos[11];
rz(-0.2570302284504399) pos[11];
cx pos[10], pos[11];
x pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(-1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[12];
x pos[13];
rz(0.2570302284504399) pos[12];
rz(0.2570302284504399) pos[13];
cx pos[12], pos[13];
rz(-0.2570302284504399) pos[13];
cx pos[12], pos[13];
x pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(-1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[14];
x pos[15];
rz(0.2570302284504399) pos[14];
rz(0.2570302284504399) pos[15];
cx pos[14], pos[15];
rz(-0.2570302284504399) pos[15];
cx pos[14], pos[15];
x pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(-1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[16];
x pos[17];
rz(0.2570302284504399) pos[16];
rz(0.2570302284504399) pos[17];
cx pos[16], pos[17];
rz(-0.2570302284504399) pos[17];
cx pos[16], pos[17];
x pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(-1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[18];
x pos[19];
rz(0.2570302284504399) pos[18];
rz(0.2570302284504399) pos[19];
cx pos[18], pos[19];
rz(-0.2570302284504399) pos[19];
cx pos[18], pos[19];
x pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(-1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[20];
x pos[21];
rz(0.2570302284504399) pos[20];
rz(0.2570302284504399) pos[21];
cx pos[20], pos[21];
rz(-0.2570302284504399) pos[21];
cx pos[20], pos[21];
x pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(-1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[22];
x pos[23];
rz(0.2570302284504399) pos[22];
rz(0.2570302284504399) pos[23];
cx pos[22], pos[23];
rz(-0.2570302284504399) pos[23];
cx pos[22], pos[23];
x pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
rz(1.2370018369535871) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(1.2370018369535871) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(1.2370018369535871) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(1.2370018369535871) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(1.2370018369535871) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
cx pos[12], pos[18];
x pos[18];
cx pos[13], pos[19];
x pos[19];
cx pos[14], pos[20];
x pos[20];
cx pos[15], pos[21];
x pos[21];
cx pos[16], pos[22];
x pos[22];
cx pos[17], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(1.2370018369535871) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[17], pos[23];
x pos[22];
cx pos[16], pos[22];
x pos[21];
cx pos[15], pos[21];
x pos[20];
cx pos[14], pos[20];
x pos[19];
cx pos[13], pos[19];
x pos[18];
cx pos[12], pos[18];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[12], work[5];
ccx work[5], pos[13], work[6];
ccx work[6], pos[14], work[7];
ccx work[7], pos[15], work[8];
ccx work[8], pos[16], work[9];
ccx work[9], pos[17], work[10];
rz(-1.6099306481359563) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[17]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[16]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[15]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[14]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[13]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[12]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.6099306481359563) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.6099306481359563) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.6099306481359563) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(-1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[0];
x pos[1];
rz(0.24369388511979279) pos[0];
rz(0.24369388511979279) pos[1];
cx pos[0], pos[1];
rz(-0.24369388511979279) pos[1];
cx pos[0], pos[1];
x pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(-1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[2];
x pos[3];
rz(0.24369388511979279) pos[2];
rz(0.24369388511979279) pos[3];
cx pos[2], pos[3];
rz(-0.24369388511979279) pos[3];
cx pos[2], pos[3];
x pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(-1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[4];
x pos[5];
rz(0.24369388511979279) pos[4];
rz(0.24369388511979279) pos[5];
cx pos[4], pos[5];
rz(-0.24369388511979279) pos[5];
cx pos[4], pos[5];
x pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(-1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[6];
x pos[7];
rz(0.24369388511979279) pos[6];
rz(0.24369388511979279) pos[7];
cx pos[6], pos[7];
rz(-0.24369388511979279) pos[7];
cx pos[6], pos[7];
x pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(-1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[8];
x pos[9];
rz(0.24369388511979279) pos[8];
rz(0.24369388511979279) pos[9];
cx pos[8], pos[9];
rz(-0.24369388511979279) pos[9];
cx pos[8], pos[9];
x pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(-1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[10];
x pos[11];
rz(0.24369388511979279) pos[10];
rz(0.24369388511979279) pos[11];
cx pos[10], pos[11];
rz(-0.24369388511979279) pos[11];
cx pos[10], pos[11];
x pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(-1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[12];
x pos[13];
rz(0.24369388511979279) pos[12];
rz(0.24369388511979279) pos[13];
cx pos[12], pos[13];
rz(-0.24369388511979279) pos[13];
cx pos[12], pos[13];
x pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(-1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[14];
x pos[15];
rz(0.24369388511979279) pos[14];
rz(0.24369388511979279) pos[15];
cx pos[14], pos[15];
rz(-0.24369388511979279) pos[15];
cx pos[14], pos[15];
x pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(-1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[16];
x pos[17];
rz(0.24369388511979279) pos[16];
rz(0.24369388511979279) pos[17];
cx pos[16], pos[17];
rz(-0.24369388511979279) pos[17];
cx pos[16], pos[17];
x pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(-1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[18];
x pos[19];
rz(0.24369388511979279) pos[18];
rz(0.24369388511979279) pos[19];
cx pos[18], pos[19];
rz(-0.24369388511979279) pos[19];
cx pos[18], pos[19];
x pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(-1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[20];
x pos[21];
rz(0.24369388511979279) pos[20];
rz(0.24369388511979279) pos[21];
cx pos[20], pos[21];
rz(-0.24369388511979279) pos[21];
cx pos[20], pos[21];
x pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(-1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[22];
x pos[23];
rz(0.24369388511979279) pos[22];
rz(0.24369388511979279) pos[23];
cx pos[22], pos[23];
rz(-0.24369388511979279) pos[23];
cx pos[22], pos[23];
x pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
rz(1.2588574001092017) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(1.2588574001092017) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(1.2588574001092017) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(1.2588574001092017) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(1.2588574001092017) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
cx pos[12], pos[18];
x pos[18];
cx pos[13], pos[19];
x pos[19];
cx pos[14], pos[20];
x pos[20];
cx pos[15], pos[21];
x pos[21];
cx pos[16], pos[22];
x pos[22];
cx pos[17], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(1.2588574001092017) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[17], pos[23];
x pos[22];
cx pos[16], pos[22];
x pos[21];
cx pos[15], pos[21];
x pos[20];
cx pos[14], pos[20];
x pos[19];
cx pos[13], pos[19];
x pos[18];
cx pos[12], pos[18];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[12], work[5];
ccx work[5], pos[13], work[6];
ccx work[6], pos[14], work[7];
ccx work[7], pos[15], work[8];
ccx work[8], pos[16], work[9];
ccx work[9], pos[17], work[10];
rz(-1.6383751822549586) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[17]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[16]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[15]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[14]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[13]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[12]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.6383751822549586) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.6383751822549586) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.6383751822549586) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(-1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[0];
x pos[1];
rz(0.21701842628768794) pos[0];
rz(0.21701842628768794) pos[1];
cx pos[0], pos[1];
rz(-0.21701842628768794) pos[1];
cx pos[0], pos[1];
x pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(-1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[2];
x pos[3];
rz(0.21701842628768794) pos[2];
rz(0.21701842628768794) pos[3];
cx pos[2], pos[3];
rz(-0.21701842628768794) pos[3];
cx pos[2], pos[3];
x pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(-1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[4];
x pos[5];
rz(0.21701842628768794) pos[4];
rz(0.21701842628768794) pos[5];
cx pos[4], pos[5];
rz(-0.21701842628768794) pos[5];
cx pos[4], pos[5];
x pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(-1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[6];
x pos[7];
rz(0.21701842628768794) pos[6];
rz(0.21701842628768794) pos[7];
cx pos[6], pos[7];
rz(-0.21701842628768794) pos[7];
cx pos[6], pos[7];
x pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(-1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[8];
x pos[9];
rz(0.21701842628768794) pos[8];
rz(0.21701842628768794) pos[9];
cx pos[8], pos[9];
rz(-0.21701842628768794) pos[9];
cx pos[8], pos[9];
x pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(-1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[10];
x pos[11];
rz(0.21701842628768794) pos[10];
rz(0.21701842628768794) pos[11];
cx pos[10], pos[11];
rz(-0.21701842628768794) pos[11];
cx pos[10], pos[11];
x pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(-1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[12];
x pos[13];
rz(0.21701842628768794) pos[12];
rz(0.21701842628768794) pos[13];
cx pos[12], pos[13];
rz(-0.21701842628768794) pos[13];
cx pos[12], pos[13];
x pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(-1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[14];
x pos[15];
rz(0.21701842628768794) pos[14];
rz(0.21701842628768794) pos[15];
cx pos[14], pos[15];
rz(-0.21701842628768794) pos[15];
cx pos[14], pos[15];
x pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(-1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[16];
x pos[17];
rz(0.21701842628768794) pos[16];
rz(0.21701842628768794) pos[17];
cx pos[16], pos[17];
rz(-0.21701842628768794) pos[17];
cx pos[16], pos[17];
x pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(-1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[18];
x pos[19];
rz(0.21701842628768794) pos[18];
rz(0.21701842628768794) pos[19];
cx pos[18], pos[19];
rz(-0.21701842628768794) pos[19];
cx pos[18], pos[19];
x pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(-1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[20];
x pos[21];
rz(0.21701842628768794) pos[20];
rz(0.21701842628768794) pos[21];
cx pos[20], pos[21];
rz(-0.21701842628768794) pos[21];
cx pos[20], pos[21];
x pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(-1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[22];
x pos[23];
rz(0.21701842628768794) pos[22];
rz(0.21701842628768794) pos[23];
cx pos[22], pos[23];
rz(-0.21701842628768794) pos[23];
cx pos[22], pos[23];
x pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
rz(1.0446469470822994) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(1.0446469470822994) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(1.0446469470822994) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(1.0446469470822994) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(1.0446469470822994) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
cx pos[12], pos[18];
x pos[18];
cx pos[13], pos[19];
x pos[19];
cx pos[14], pos[20];
x pos[20];
cx pos[15], pos[21];
x pos[21];
cx pos[16], pos[22];
x pos[22];
cx pos[17], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(1.0446469470822994) work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[17], pos[23];
x pos[22];
cx pos[16], pos[22];
x pos[21];
cx pos[15], pos[21];
x pos[20];
cx pos[14], pos[20];
x pos[19];
cx pos[13], pos[19];
x pos[18];
cx pos[12], pos[18];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[12], work[5];
ccx work[5], pos[13], work[6];
ccx work[6], pos[14], work[7];
ccx work[7], pos[15], work[8];
ccx work[8], pos[16], work[9];
ccx work[9], pos[17], work[10];
rz(-1.3595849952262897) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[17]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[16]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[15]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[14]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[13]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[12]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.3595849952262897) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.3595849952262897) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-1.3595849952262897) work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(-1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[0];
x pos[1];
rz(0.09396281262686353) pos[0];
rz(0.09396281262686353) pos[1];
cx pos[0], pos[1];
rz(-0.09396281262686353) pos[1];
cx pos[0], pos[1];
x pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(-1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[2];
x pos[3];
rz(0.09396281262686353) pos[2];
rz(0.09396281262686353) pos[3];
cx pos[2], pos[3];
rz(-0.09396281262686353) pos[3];
cx pos[2], pos[3];
x pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(-1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[4];
x pos[5];
rz(0.09396281262686353) pos[4];
rz(0.09396281262686353) pos[5];
cx pos[4], pos[5];
rz(-0.09396281262686353) pos[5];
cx pos[4], pos[5];
x pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(-1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[6];
x pos[7];
rz(0.09396281262686353) pos[6];
rz(0.09396281262686353) pos[7];
cx pos[6], pos[7];
rz(-0.09396281262686353) pos[7];
cx pos[6], pos[7];
x pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(-1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[8];
x pos[9];
rz(0.09396281262686353) pos[8];
rz(0.09396281262686353) pos[9];
cx pos[8], pos[9];
rz(-0.09396281262686353) pos[9];
cx pos[8], pos[9];
x pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(-1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[10];
x pos[11];
rz(0.09396281262686353) pos[10];
rz(0.09396281262686353) pos[11];
cx pos[10], pos[11];
rz(-0.09396281262686353) pos[11];
cx pos[10], pos[11];
x pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(-1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[12];
x pos[13];
rz(0.09396281262686353) pos[12];
rz(0.09396281262686353) pos[13];
cx pos[12], pos[13];
rz(-0.09396281262686353) pos[13];
cx pos[12], pos[13];
x pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(-1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[14];
x pos[15];
rz(0.09396281262686353) pos[14];
rz(0.09396281262686353) pos[15];
cx pos[14], pos[15];
rz(-0.09396281262686353) pos[15];
cx pos[14], pos[15];
x pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(-1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[16];
x pos[17];
rz(0.09396281262686353) pos[16];
rz(0.09396281262686353) pos[17];
cx pos[16], pos[17];
rz(-0.09396281262686353) pos[17];
cx pos[16], pos[17];
x pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(-1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[18];
x pos[19];
rz(0.09396281262686353) pos[18];
rz(0.09396281262686353) pos[19];
cx pos[18], pos[19];
rz(-0.09396281262686353) pos[19];
cx pos[18], pos[19];
x pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(-1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[20];
x pos[21];
rz(0.09396281262686353) pos[20];
rz(0.09396281262686353) pos[21];
cx pos[20], pos[21];
rz(-0.09396281262686353) pos[21];
cx pos[20], pos[21];
x pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(-1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[22];
x pos[23];
rz(0.09396281262686353) pos[22];
rz(0.09396281262686353) pos[23];
cx pos[22], pos[23];
rz(-0.09396281262686353) pos[23];
cx pos[22], pos[23];
x pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
h anc[0];
rz(pi/3) anc[0];
rz(pi/3) pos[0];
cx anc[0], pos[0];
rz(-pi/3) pos[0];
cx anc[0], pos[0];
rz(2*pi/3) anc[0];
rz(2*pi/3) pos[1];
cx anc[0], pos[1];
rz(-2*pi/3) pos[1];
cx anc[0], pos[1];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(-1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[0];
x pos[1];
ccx pos[0], pos[1], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[0], pos[1]; }
if (c[0]) { x work[0]; }
x pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(-1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[2];
x pos[3];
ccx pos[2], pos[3], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[2], pos[3]; }
if (c[0]) { x work[0]; }
x pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(-1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[4];
x pos[5];
ccx pos[4], pos[5], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[4], pos[5]; }
if (c[0]) { x work[0]; }
x pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(-1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[6];
x pos[7];
ccx pos[6], pos[7], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(-1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[8];
x pos[9];
ccx pos[8], pos[9], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[8], pos[9]; }
if (c[0]) { x work[0]; }
x pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(-1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[10];
x pos[11];
ccx pos[10], pos[11], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[10], pos[11]; }
if (c[0]) { x work[0]; }
x pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(-1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[12];
x pos[13];
ccx pos[12], pos[13], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(-1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[14];
x pos[15];
ccx pos[14], pos[15], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[14], pos[15]; }
if (c[0]) { x work[0]; }
x pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(-1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[16];
x pos[17];
ccx pos[16], pos[17], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[16], pos[17]; }
if (c[0]) { x work[0]; }
x pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(-1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[18];
x pos[19];
ccx pos[18], pos[19], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(-1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[20];
x pos[21];
ccx pos[20], pos[21], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[20], pos[21]; }
if (c[0]) { x work[0]; }
x pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(-1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[22];
x pos[23];
ccx pos[22], pos[23], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[22], pos[23]; }
if (c[0]) { x work[0]; }
x pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
rz(-0.317382) anc[0];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
cx pos[12], pos[18];
x pos[18];
cx pos[13], pos[19];
x pos[19];
cx pos[14], pos[20];
x pos[20];
cx pos[15], pos[21];
x pos[21];
cx pos[16], pos[22];
x pos[22];
cx pos[17], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[17], pos[23];
x pos[22];
cx pos[16], pos[22];
x pos[21];
cx pos[15], pos[21];
x pos[20];
cx pos[14], pos[20];
x pos[19];
cx pos[13], pos[19];
x pos[18];
cx pos[12], pos[18];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[12], work[5];
ccx work[5], pos[13], work[6];
ccx work[6], pos[14], work[7];
ccx work[7], pos[15], work[8];
ccx work[8], pos[16], work[9];
ccx work[9], pos[17], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[17]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[16]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[15]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[14]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[13]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[12]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(-1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[0];
x pos[1];
ccx pos[0], pos[1], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[0], pos[1]; }
if (c[0]) { x work[0]; }
x pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(-1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[2];
x pos[3];
ccx pos[2], pos[3], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[2], pos[3]; }
if (c[0]) { x work[0]; }
x pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(-1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[4];
x pos[5];
ccx pos[4], pos[5], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[4], pos[5]; }
if (c[0]) { x work[0]; }
x pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(-1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[6];
x pos[7];
ccx pos[6], pos[7], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(-1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[8];
x pos[9];
ccx pos[8], pos[9], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[8], pos[9]; }
if (c[0]) { x work[0]; }
x pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(-1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[10];
x pos[11];
ccx pos[10], pos[11], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[10], pos[11]; }
if (c[0]) { x work[0]; }
x pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(-1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[12];
x pos[13];
ccx pos[12], pos[13], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(-1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[14];
x pos[15];
ccx pos[14], pos[15], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[14], pos[15]; }
if (c[0]) { x work[0]; }
x pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(-1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[16];
x pos[17];
ccx pos[16], pos[17], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[16], pos[17]; }
if (c[0]) { x work[0]; }
x pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(-1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[18];
x pos[19];
ccx pos[18], pos[19], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(-1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[20];
x pos[21];
ccx pos[20], pos[21], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[20], pos[21]; }
if (c[0]) { x work[0]; }
x pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(-1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[22];
x pos[23];
ccx pos[22], pos[23], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[22], pos[23]; }
if (c[0]) { x work[0]; }
x pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
rz(-0.634764) anc[0];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
cx pos[12], pos[18];
x pos[18];
cx pos[13], pos[19];
x pos[19];
cx pos[14], pos[20];
x pos[20];
cx pos[15], pos[21];
x pos[21];
cx pos[16], pos[22];
x pos[22];
cx pos[17], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[17], pos[23];
x pos[22];
cx pos[16], pos[22];
x pos[21];
cx pos[15], pos[21];
x pos[20];
cx pos[14], pos[20];
x pos[19];
cx pos[13], pos[19];
x pos[18];
cx pos[12], pos[18];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[12], work[5];
ccx work[5], pos[13], work[6];
ccx work[6], pos[14], work[7];
ccx work[7], pos[15], work[8];
ccx work[8], pos[16], work[9];
ccx work[9], pos[17], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[17]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[16]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[15]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[14]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[13]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[12]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(-1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[0];
x pos[1];
ccx pos[0], pos[1], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[0], pos[1]; }
if (c[0]) { x work[0]; }
x pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(-1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[2];
x pos[3];
ccx pos[2], pos[3], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[2], pos[3]; }
if (c[0]) { x work[0]; }
x pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(-1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[4];
x pos[5];
ccx pos[4], pos[5], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[4], pos[5]; }
if (c[0]) { x work[0]; }
x pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(-1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[6];
x pos[7];
ccx pos[6], pos[7], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(-1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[8];
x pos[9];
ccx pos[8], pos[9], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[8], pos[9]; }
if (c[0]) { x work[0]; }
x pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(-1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[10];
x pos[11];
ccx pos[10], pos[11], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[10], pos[11]; }
if (c[0]) { x work[0]; }
x pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(-1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[12];
x pos[13];
ccx pos[12], pos[13], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(-1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[14];
x pos[15];
ccx pos[14], pos[15], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[14], pos[15]; }
if (c[0]) { x work[0]; }
x pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(-1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[16];
x pos[17];
ccx pos[16], pos[17], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[16], pos[17]; }
if (c[0]) { x work[0]; }
x pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(-1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[18];
x pos[19];
ccx pos[18], pos[19], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(-1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[20];
x pos[21];
ccx pos[20], pos[21], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[20], pos[21]; }
if (c[0]) { x work[0]; }
x pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(-1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[22];
x pos[23];
ccx pos[22], pos[23], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[22], pos[23]; }
if (c[0]) { x work[0]; }
x pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
rz(-0.634764) anc[0];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
cx pos[12], pos[18];
x pos[18];
cx pos[13], pos[19];
x pos[19];
cx pos[14], pos[20];
x pos[20];
cx pos[15], pos[21];
x pos[21];
cx pos[16], pos[22];
x pos[22];
cx pos[17], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[17], pos[23];
x pos[22];
cx pos[16], pos[22];
x pos[21];
cx pos[15], pos[21];
x pos[20];
cx pos[14], pos[20];
x pos[19];
cx pos[13], pos[19];
x pos[18];
cx pos[12], pos[18];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[12], work[5];
ccx work[5], pos[13], work[6];
ccx work[6], pos[14], work[7];
ccx work[7], pos[15], work[8];
ccx work[8], pos[16], work[9];
ccx work[9], pos[17], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[17]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[16]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[15]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[14]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[13]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[12]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(-1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[0];
x pos[1];
ccx pos[0], pos[1], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[0], pos[1]; }
if (c[0]) { x work[0]; }
x pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(-1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[2];
x pos[3];
ccx pos[2], pos[3], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[2], pos[3]; }
if (c[0]) { x work[0]; }
x pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(-1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[4];
x pos[5];
ccx pos[4], pos[5], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[4], pos[5]; }
if (c[0]) { x work[0]; }
x pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(-1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[6];
x pos[7];
ccx pos[6], pos[7], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(-1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[8];
x pos[9];
ccx pos[8], pos[9], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[8], pos[9]; }
if (c[0]) { x work[0]; }
x pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(-1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[10];
x pos[11];
ccx pos[10], pos[11], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[10], pos[11]; }
if (c[0]) { x work[0]; }
x pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(-1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[12];
x pos[13];
ccx pos[12], pos[13], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(-1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[14];
x pos[15];
ccx pos[14], pos[15], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[14], pos[15]; }
if (c[0]) { x work[0]; }
x pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(-1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[16];
x pos[17];
ccx pos[16], pos[17], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[16], pos[17]; }
if (c[0]) { x work[0]; }
x pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(-1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[18];
x pos[19];
ccx pos[18], pos[19], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(-1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[20];
x pos[21];
ccx pos[20], pos[21], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[20], pos[21]; }
if (c[0]) { x work[0]; }
x pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(-1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[22];
x pos[23];
ccx pos[22], pos[23], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[22], pos[23]; }
if (c[0]) { x work[0]; }
x pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
rz(-0.634764) anc[0];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
cx pos[12], pos[18];
x pos[18];
cx pos[13], pos[19];
x pos[19];
cx pos[14], pos[20];
x pos[20];
cx pos[15], pos[21];
x pos[21];
cx pos[16], pos[22];
x pos[22];
cx pos[17], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[17], pos[23];
x pos[22];
cx pos[16], pos[22];
x pos[21];
cx pos[15], pos[21];
x pos[20];
cx pos[14], pos[20];
x pos[19];
cx pos[13], pos[19];
x pos[18];
cx pos[12], pos[18];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[12], work[5];
ccx work[5], pos[13], work[6];
ccx work[6], pos[14], work[7];
ccx work[7], pos[15], work[8];
ccx work[8], pos[16], work[9];
ccx work[9], pos[17], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[17]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[16]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[15]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[14]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[13]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[12]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(-1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[0];
x pos[1];
ccx pos[0], pos[1], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[0], pos[1]; }
if (c[0]) { x work[0]; }
x pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(-1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[2];
x pos[3];
ccx pos[2], pos[3], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[2], pos[3]; }
if (c[0]) { x work[0]; }
x pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(-1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[4];
x pos[5];
ccx pos[4], pos[5], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[4], pos[5]; }
if (c[0]) { x work[0]; }
x pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(-1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[6];
x pos[7];
ccx pos[6], pos[7], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(-1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[8];
x pos[9];
ccx pos[8], pos[9], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[8], pos[9]; }
if (c[0]) { x work[0]; }
x pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(-1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[10];
x pos[11];
ccx pos[10], pos[11], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[10], pos[11]; }
if (c[0]) { x work[0]; }
x pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(-1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[12];
x pos[13];
ccx pos[12], pos[13], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(-1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[14];
x pos[15];
ccx pos[14], pos[15], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[14], pos[15]; }
if (c[0]) { x work[0]; }
x pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(-1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[16];
x pos[17];
ccx pos[16], pos[17], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[16], pos[17]; }
if (c[0]) { x work[0]; }
x pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(-1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[18];
x pos[19];
ccx pos[18], pos[19], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(-1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[20];
x pos[21];
ccx pos[20], pos[21], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[20], pos[21]; }
if (c[0]) { x work[0]; }
x pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(-1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[22];
x pos[23];
ccx pos[22], pos[23], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[22], pos[23]; }
if (c[0]) { x work[0]; }
x pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
rz(-0.634764) anc[0];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
cx pos[12], pos[18];
x pos[18];
cx pos[13], pos[19];
x pos[19];
cx pos[14], pos[20];
x pos[20];
cx pos[15], pos[21];
x pos[21];
cx pos[16], pos[22];
x pos[22];
cx pos[17], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[17], pos[23];
x pos[22];
cx pos[16], pos[22];
x pos[21];
cx pos[15], pos[21];
x pos[20];
cx pos[14], pos[20];
x pos[19];
cx pos[13], pos[19];
x pos[18];
cx pos[12], pos[18];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[12], work[5];
ccx work[5], pos[13], work[6];
ccx work[6], pos[14], work[7];
ccx work[7], pos[15], work[8];
ccx work[8], pos[16], work[9];
ccx work[9], pos[17], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[17]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[16]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[15]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[14]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[13]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[12]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(-1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[0];
x pos[1];
ccx pos[0], pos[1], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[0], pos[1]; }
if (c[0]) { x work[0]; }
x pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(-1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[2];
x pos[3];
ccx pos[2], pos[3], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[2], pos[3]; }
if (c[0]) { x work[0]; }
x pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(-1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[4];
x pos[5];
ccx pos[4], pos[5], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[4], pos[5]; }
if (c[0]) { x work[0]; }
x pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(-1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[6];
x pos[7];
ccx pos[6], pos[7], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(-1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[8];
x pos[9];
ccx pos[8], pos[9], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[8], pos[9]; }
if (c[0]) { x work[0]; }
x pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(-1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[10];
x pos[11];
ccx pos[10], pos[11], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[10], pos[11]; }
if (c[0]) { x work[0]; }
x pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(-1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[12];
x pos[13];
ccx pos[12], pos[13], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(-1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[14];
x pos[15];
ccx pos[14], pos[15], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[14], pos[15]; }
if (c[0]) { x work[0]; }
x pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(-1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[16];
x pos[17];
ccx pos[16], pos[17], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[16], pos[17]; }
if (c[0]) { x work[0]; }
x pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(-1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[18];
x pos[19];
ccx pos[18], pos[19], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(-1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[20];
x pos[21];
ccx pos[20], pos[21], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[20], pos[21]; }
if (c[0]) { x work[0]; }
x pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(-1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[22];
x pos[23];
ccx pos[22], pos[23], work[0];
rz(0.0793455) anc[0];
rz(0.0793455) work[0];
cx anc[0], work[0];
rz(-0.0793455) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[22], pos[23]; }
if (c[0]) { x work[0]; }
x pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
rz(-0.634764) anc[0];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
cx pos[12], pos[18];
x pos[18];
cx pos[13], pos[19];
x pos[19];
cx pos[14], pos[20];
x pos[20];
cx pos[15], pos[21];
x pos[21];
cx pos[16], pos[22];
x pos[22];
cx pos[17], pos[23];
x pos[23];
ccx pos[18], pos[19], work[0];
ccx work[0], pos[20], work[1];
ccx work[1], pos[21], work[2];
ccx work[2], pos[22], work[3];
ccx work[3], pos[23], work[4];
rz(0.24556637774999998) anc[0];
rz(0.24556637774999998) work[4];
cx anc[0], work[4];
rz(-0.24556637774999998) work[4];
cx anc[0], work[4];
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[23]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[22]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[21]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[20]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[17], pos[23];
x pos[22];
cx pos[16], pos[22];
x pos[21];
cx pos[15], pos[21];
x pos[20];
cx pos[14], pos[20];
x pos[19];
cx pos[13], pos[19];
x pos[18];
cx pos[12], pos[18];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[12], work[5];
ccx work[5], pos[13], work[6];
ccx work[6], pos[14], work[7];
ccx work[7], pos[15], work[8];
ccx work[8], pos[16], work[9];
ccx work[9], pos[17], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[17]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[16]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[15]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[14]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[13]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[12]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[6];
x pos[6];
cx pos[1], pos[7];
x pos[7];
cx pos[2], pos[8];
x pos[8];
cx pos[3], pos[9];
x pos[9];
cx pos[4], pos[10];
x pos[10];
cx pos[5], pos[11];
x pos[11];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[6], pos[7], work[0];
ccx work[0], pos[8], work[1];
ccx work[1], pos[9], work[2];
ccx work[2], pos[10], work[3];
ccx work[3], pos[11], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[11]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[10]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[9]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[8]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[11];
cx pos[5], pos[11];
x pos[10];
cx pos[4], pos[10];
x pos[9];
cx pos[3], pos[9];
x pos[8];
cx pos[2], pos[8];
x pos[7];
cx pos[1], pos[7];
x pos[6];
cx pos[0], pos[6];
cx pos[0], pos[12];
x pos[12];
cx pos[1], pos[13];
x pos[13];
cx pos[2], pos[14];
x pos[14];
cx pos[3], pos[15];
x pos[15];
cx pos[4], pos[16];
x pos[16];
cx pos[5], pos[17];
x pos[17];
cx pos[0], pos[18];
x pos[18];
cx pos[1], pos[19];
x pos[19];
cx pos[2], pos[20];
x pos[20];
cx pos[3], pos[21];
x pos[21];
cx pos[4], pos[22];
x pos[22];
cx pos[5], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[5], pos[23];
x pos[22];
cx pos[4], pos[22];
x pos[21];
cx pos[3], pos[21];
x pos[20];
cx pos[2], pos[20];
x pos[19];
cx pos[1], pos[19];
x pos[18];
cx pos[0], pos[18];
x pos[17];
cx pos[5], pos[17];
x pos[16];
cx pos[4], pos[16];
x pos[15];
cx pos[3], pos[15];
x pos[14];
cx pos[2], pos[14];
x pos[13];
cx pos[1], pos[13];
x pos[12];
cx pos[0], pos[12];
cx pos[6], pos[12];
x pos[12];
cx pos[7], pos[13];
x pos[13];
cx pos[8], pos[14];
x pos[14];
cx pos[9], pos[15];
x pos[15];
cx pos[10], pos[16];
x pos[16];
cx pos[11], pos[17];
x pos[17];
cx pos[6], pos[18];
x pos[18];
cx pos[7], pos[19];
x pos[19];
cx pos[8], pos[20];
x pos[20];
cx pos[9], pos[21];
x pos[21];
cx pos[10], pos[22];
x pos[22];
cx pos[11], pos[23];
x pos[23];
ccx pos[12], pos[13], work[0];
ccx work[0], pos[14], work[1];
ccx work[1], pos[15], work[2];
ccx work[2], pos[16], work[3];
ccx work[3], pos[17], work[4];
ccx work[4], pos[18], work[5];
ccx work[5], pos[19], work[6];
ccx work[6], pos[20], work[7];
ccx work[7], pos[21], work[8];
ccx work[8], pos[22], work[9];
ccx work[9], pos[23], work[10];
rz(-0.3195992325) anc[0];
rz(-0.3195992325) work[10];
cx anc[0], work[10];
rz(0.3195992325) work[10];
cx anc[0], work[10];
h work[10];
c[10] = measure work[10];
if (c[10]) { cz work[9], pos[23]; }
if (c[10]) { x work[10]; }
h work[9];
c[9] = measure work[9];
if (c[9]) { cz work[8], pos[22]; }
if (c[9]) { x work[9]; }
h work[8];
c[8] = measure work[8];
if (c[8]) { cz work[7], pos[21]; }
if (c[8]) { x work[8]; }
h work[7];
c[7] = measure work[7];
if (c[7]) { cz work[6], pos[20]; }
if (c[7]) { x work[7]; }
h work[6];
c[6] = measure work[6];
if (c[6]) { cz work[5], pos[19]; }
if (c[6]) { x work[6]; }
h work[5];
c[5] = measure work[5];
if (c[5]) { cz work[4], pos[18]; }
if (c[5]) { x work[5]; }
h work[4];
c[4] = measure work[4];
if (c[4]) { cz work[3], pos[17]; }
if (c[4]) { x work[4]; }
h work[3];
c[3] = measure work[3];
if (c[3]) { cz work[2], pos[16]; }
if (c[3]) { x work[3]; }
h work[2];
c[2] = measure work[2];
if (c[2]) { cz work[1], pos[15]; }
if (c[2]) { x work[2]; }
h work[1];
c[1] = measure work[1];
if (c[1]) { cz work[0], pos[14]; }
if (c[1]) { x work[1]; }
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[23];
cx pos[11], pos[23];
x pos[22];
cx pos[10], pos[22];
x pos[21];
cx pos[9], pos[21];
x pos[20];
cx pos[8], pos[20];
x pos[19];
cx pos[7], pos[19];
x pos[18];
cx pos[6], pos[18];
x pos[17];
cx pos[11], pos[17];
x pos[16];
cx pos[10], pos[16];
x pos[15];
cx pos[9], pos[15];
x pos[14];
cx pos[8], pos[14];
x pos[13];
cx pos[7], pos[13];
x pos[12];
cx pos[6], pos[12];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(-1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[0];
x pos[1];
ccx pos[0], pos[1], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[0], pos[1]; }
if (c[0]) { x work[0]; }
x pos[0];
x pos[1];
sdg pos[1];
h pos[1];
rz(1.230959417340775) pos[1];
h pos[1];
s pos[1];
x pos[1];
sdg pos[0];
h pos[0];
t pos[0];
h pos[0];
s pos[0];
cx pos[1], pos[0];
sdg pos[0];
h pos[0];
tdg pos[0];
h pos[0];
s pos[0];
x pos[1];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(-1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[2];
x pos[3];
ccx pos[2], pos[3], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[2], pos[3]; }
if (c[0]) { x work[0]; }
x pos[2];
x pos[3];
sdg pos[3];
h pos[3];
rz(1.230959417340775) pos[3];
h pos[3];
s pos[3];
x pos[3];
sdg pos[2];
h pos[2];
t pos[2];
h pos[2];
s pos[2];
cx pos[3], pos[2];
sdg pos[2];
h pos[2];
tdg pos[2];
h pos[2];
s pos[2];
x pos[3];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(-1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[4];
x pos[5];
ccx pos[4], pos[5], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[4], pos[5]; }
if (c[0]) { x work[0]; }
x pos[4];
x pos[5];
sdg pos[5];
h pos[5];
rz(1.230959417340775) pos[5];
h pos[5];
s pos[5];
x pos[5];
sdg pos[4];
h pos[4];
t pos[4];
h pos[4];
s pos[4];
cx pos[5], pos[4];
sdg pos[4];
h pos[4];
tdg pos[4];
h pos[4];
s pos[4];
x pos[5];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(-1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[6];
x pos[7];
ccx pos[6], pos[7], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[6], pos[7]; }
if (c[0]) { x work[0]; }
x pos[6];
x pos[7];
sdg pos[7];
h pos[7];
rz(1.230959417340775) pos[7];
h pos[7];
s pos[7];
x pos[7];
sdg pos[6];
h pos[6];
t pos[6];
h pos[6];
s pos[6];
cx pos[7], pos[6];
sdg pos[6];
h pos[6];
tdg pos[6];
h pos[6];
s pos[6];
x pos[7];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(-1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[8];
x pos[9];
ccx pos[8], pos[9], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[8], pos[9]; }
if (c[0]) { x work[0]; }
x pos[8];
x pos[9];
sdg pos[9];
h pos[9];
rz(1.230959417340775) pos[9];
h pos[9];
s pos[9];
x pos[9];
sdg pos[8];
h pos[8];
t pos[8];
h pos[8];
s pos[8];
cx pos[9], pos[8];
sdg pos[8];
h pos[8];
tdg pos[8];
h pos[8];
s pos[8];
x pos[9];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(-1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[10];
x pos[11];
ccx pos[10], pos[11], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[10], pos[11]; }
if (c[0]) { x work[0]; }
x pos[10];
x pos[11];
sdg pos[11];
h pos[11];
rz(1.230959417340775) pos[11];
h pos[11];
s pos[11];
x pos[11];
sdg pos[10];
h pos[10];
t pos[10];
h pos[10];
s pos[10];
cx pos[11], pos[10];
sdg pos[10];
h pos[10];
tdg pos[10];
h pos[10];
s pos[10];
x pos[11];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(-1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[12];
x pos[13];
ccx pos[12], pos[13], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[12], pos[13]; }
if (c[0]) { x work[0]; }
x pos[12];
x pos[13];
sdg pos[13];
h pos[13];
rz(1.230959417340775) pos[13];
h pos[13];
s pos[13];
x pos[13];
sdg pos[12];
h pos[12];
t pos[12];
h pos[12];
s pos[12];
cx pos[13], pos[12];
sdg pos[12];
h pos[12];
tdg pos[12];
h pos[12];
s pos[12];
x pos[13];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(-1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[14];
x pos[15];
ccx pos[14], pos[15], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[14], pos[15]; }
if (c[0]) { x work[0]; }
x pos[14];
x pos[15];
sdg pos[15];
h pos[15];
rz(1.230959417340775) pos[15];
h pos[15];
s pos[15];
x pos[15];
sdg pos[14];
h pos[14];
t pos[14];
h pos[14];
s pos[14];
cx pos[15], pos[14];
sdg pos[14];
h pos[14];
tdg pos[14];
h pos[14];
s pos[14];
x pos[15];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(-1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[16];
x pos[17];
ccx pos[16], pos[17], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[16], pos[17]; }
if (c[0]) { x work[0]; }
x pos[16];
x pos[17];
sdg pos[17];
h pos[17];
rz(1.230959417340775) pos[17];
h pos[17];
s pos[17];
x pos[17];
sdg pos[16];
h pos[16];
t pos[16];
h pos[16];
s pos[16];
cx pos[17], pos[16];
sdg pos[16];
h pos[16];
tdg pos[16];
h pos[16];
s pos[16];
x pos[17];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(-1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[18];
x pos[19];
ccx pos[18], pos[19], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[18], pos[19]; }
if (c[0]) { x work[0]; }
x pos[18];
x pos[19];
sdg pos[19];
h pos[19];
rz(1.230959417340775) pos[19];
h pos[19];
s pos[19];
x pos[19];
sdg pos[18];
h pos[18];
t pos[18];
h pos[18];
s pos[18];
cx pos[19], pos[18];
sdg pos[18];
h pos[18];
tdg pos[18];
h pos[18];
s pos[18];
x pos[19];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(-1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[20];
x pos[21];
ccx pos[20], pos[21], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[20], pos[21]; }
if (c[0]) { x work[0]; }
x pos[20];
x pos[21];
sdg pos[21];
h pos[21];
rz(1.230959417340775) pos[21];
h pos[21];
s pos[21];
x pos[21];
sdg pos[20];
h pos[20];
t pos[20];
h pos[20];
s pos[20];
cx pos[21], pos[20];
sdg pos[20];
h pos[20];
tdg pos[20];
h pos[20];
s pos[20];
x pos[21];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(-1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[22];
x pos[23];
ccx pos[22], pos[23], work[0];
rz(0.03967275) anc[0];
rz(0.03967275) work[0];
cx anc[0], work[0];
rz(-0.03967275) work[0];
cx anc[0], work[0];
h work[0];
c[0] = measure work[0];
if (c[0]) { cz pos[22], pos[23]; }
if (c[0]) { x work[0]; }
x pos[22];
x pos[23];
sdg pos[23];
h pos[23];
rz(1.230959417340775) pos[23];
h pos[23];
s pos[23];
x pos[23];
sdg pos[22];
h pos[22];
t pos[22];
h pos[22];
s pos[22];
cx pos[23], pos[22];
sdg pos[22];
h pos[22];
tdg pos[22];
h pos[22];
s pos[22];
x pos[23];
rz(-0.317382) anc[0];
rz(-pi/3) anc[0];
rz(-pi/3) pos[0];
cx anc[0], pos[0];
rz(pi/3) pos[0];
cx anc[0], pos[0];
rz(-2*pi/3) anc[0];
rz(-2*pi/3) pos[1];
cx anc[0], pos[1];
rz(2*pi/3) pos[1];
cx anc[0], pos[1];
rz(-9.197334080622637) anc[0];
h anc[0];
m[0] = measure anc[0];
