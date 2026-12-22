OPENQASM 3.0;
include "stdgates.inc";
bit[16] c;
qubit[176] q;
ccx q[41], q[42], q[160];
cx q[160], q[40];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[41], q[42]; }
if (c[0]) { x q[160]; }
cx q[41], q[40];
cx q[42], q[40];
ccx q[43], q[42], q[160];
cx q[160], q[41];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[43], q[42]; }
if (c[0]) { x q[160]; }
cx q[44], q[43];
ccx q[43], q[41], q[160];
cx q[160], q[42];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[43], q[41]; }
if (c[0]) { x q[160]; }
cx q[44], q[43];
ccx q[44], q[42], q[160];
cx q[160], q[41];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[44], q[42]; }
if (c[0]) { x q[160]; }
swap q[43], q[44];
ccx q[6], q[7], q[161];
cx q[161], q[5];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[6], q[7]; }
if (c[1]) { x q[161]; }
cx q[6], q[5];
cx q[7], q[5];
ccx q[8], q[7], q[161];
cx q[161], q[6];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[8], q[7]; }
if (c[1]) { x q[161]; }
cx q[9], q[8];
ccx q[8], q[6], q[161];
cx q[161], q[7];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[8], q[6]; }
if (c[1]) { x q[161]; }
cx q[9], q[8];
ccx q[9], q[7], q[161];
cx q[161], q[6];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[9], q[7]; }
if (c[1]) { x q[161]; }
swap q[8], q[9];
ccx q[4], q[17], q[162];
cx q[162], q[16];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[4], q[17]; }
if (c[2]) { x q[162]; }
cx q[4], q[3];
ccx q[3], q[16], q[162];
cx q[162], q[17];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[3], q[16]; }
if (c[2]) { x q[162]; }
cx q[4], q[3];
ccx q[3], q[17], q[162];
cx q[162], q[16];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[3], q[17]; }
if (c[2]) { x q[162]; }
cx q[0], q[15];
cx q[2], q[1];
ccx q[1], q[16], q[163];
cx q[163], q[15];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[1], q[16]; }
if (c[3]) { x q[163]; }
cx q[2], q[1];
ccx q[2], q[17], q[163];
cx q[163], q[15];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[2], q[17]; }
if (c[3]) { x q[163]; }
cx q[1], q[16];
cx q[2], q[17];
ccx q[4], q[18], q[164];
cx q[164], q[19];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[4], q[18]; }
if (c[4]) { x q[164]; }
cx q[4], q[3];
ccx q[3], q[19], q[162];
cx q[162], q[18];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[3], q[19]; }
if (c[2]) { x q[162]; }
cx q[4], q[3];
ccx q[3], q[18], q[160];
cx q[160], q[19];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[3], q[18]; }
if (c[0]) { x q[160]; }
cx q[3], q[18];
cx q[4], q[19];
ccx q[9], q[17], q[163];
cx q[163], q[16];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[9], q[17]; }
if (c[3]) { x q[163]; }
cx q[9], q[8];
ccx q[8], q[16], q[163];
cx q[163], q[17];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[8], q[16]; }
if (c[3]) { x q[163]; }
cx q[9], q[8];
ccx q[8], q[17], q[163];
cx q[163], q[16];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[8], q[17]; }
if (c[3]) { x q[163]; }
cx q[5], q[15];
cx q[7], q[6];
ccx q[6], q[16], q[160];
cx q[160], q[15];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[6], q[16]; }
if (c[0]) { x q[160]; }
cx q[7], q[6];
ccx q[7], q[17], q[160];
cx q[160], q[15];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[7], q[17]; }
if (c[0]) { x q[160]; }
cx q[6], q[16];
cx q[7], q[17];
ccx q[9], q[18], q[161];
cx q[161], q[19];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[9], q[18]; }
if (c[1]) { x q[161]; }
cx q[9], q[8];
ccx q[8], q[19], q[161];
cx q[161], q[18];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[8], q[19]; }
if (c[1]) { x q[161]; }
cx q[9], q[8];
ccx q[8], q[18], q[161];
cx q[161], q[19];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[8], q[18]; }
if (c[1]) { x q[161]; }
cx q[8], q[18];
cx q[9], q[19];
ccx q[44], q[17], q[160];
cx q[160], q[16];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[44], q[17]; }
if (c[0]) { x q[160]; }
cx q[44], q[43];
ccx q[43], q[16], q[160];
cx q[160], q[17];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[43], q[16]; }
if (c[0]) { x q[160]; }
cx q[44], q[43];
ccx q[43], q[17], q[160];
cx q[160], q[16];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[43], q[17]; }
if (c[0]) { x q[160]; }
cx q[40], q[15];
cx q[42], q[41];
ccx q[41], q[16], q[161];
cx q[161], q[15];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[41], q[16]; }
if (c[1]) { x q[161]; }
cx q[42], q[41];
ccx q[42], q[17], q[161];
cx q[161], q[15];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[42], q[17]; }
if (c[1]) { x q[161]; }
cx q[41], q[16];
cx q[42], q[17];
ccx q[44], q[18], q[163];
cx q[163], q[19];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[44], q[18]; }
if (c[3]) { x q[163]; }
cx q[44], q[43];
ccx q[43], q[19], q[160];
cx q[160], q[18];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[43], q[19]; }
if (c[0]) { x q[160]; }
cx q[44], q[43];
ccx q[43], q[18], q[160];
cx q[160], q[19];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[43], q[18]; }
if (c[0]) { x q[160]; }
cx q[43], q[18];
cx q[44], q[19];
rz(0.11250000000000006) q[15];
cx q[18], q[15];
cx q[16], q[15];
rz(-0.11250000000000004) q[15];
cx q[16], q[15];
cx q[18], q[15];
cx q[18], q[15];
cx q[17], q[15];
rz(-0.11249999999999981) q[15];
cx q[17], q[15];
cx q[18], q[15];
cx q[18], q[15];
cx q[17], q[15];
cx q[16], q[15];
rz(-0.11249999999999993) q[15];
cx q[16], q[15];
cx q[17], q[15];
cx q[18], q[15];
cx q[19], q[15];
rz(-0.3375000000000002) q[15];
cx q[19], q[15];
cx q[19], q[15];
cx q[18], q[15];
cx q[16], q[15];
rz(-0.11250000000000002) q[15];
cx q[16], q[15];
cx q[18], q[15];
cx q[19], q[15];
cx q[19], q[15];
cx q[18], q[15];
cx q[17], q[15];
rz(-0.11249999999999999) q[15];
cx q[17], q[15];
cx q[18], q[15];
cx q[19], q[15];
cx q[19], q[15];
cx q[18], q[15];
cx q[17], q[15];
cx q[16], q[15];
rz(-0.1124999999999999) q[15];
cx q[16], q[15];
cx q[17], q[15];
cx q[18], q[15];
cx q[19], q[15];
ccx q[41], q[42], q[161];
cx q[161], q[40];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[41], q[42]; }
if (c[1]) { x q[161]; }
cx q[41], q[40];
cx q[42], q[40];
ccx q[43], q[42], q[161];
cx q[161], q[41];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[43], q[42]; }
if (c[1]) { x q[161]; }
cx q[44], q[43];
ccx q[43], q[41], q[161];
cx q[161], q[42];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[43], q[41]; }
if (c[1]) { x q[161]; }
cx q[44], q[43];
ccx q[44], q[42], q[161];
cx q[161], q[41];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[44], q[42]; }
if (c[1]) { x q[161]; }
swap q[43], q[44];
ccx q[6], q[7], q[162];
cx q[162], q[5];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[6], q[7]; }
if (c[2]) { x q[162]; }
cx q[6], q[5];
cx q[7], q[5];
ccx q[8], q[7], q[162];
cx q[162], q[6];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[8], q[7]; }
if (c[2]) { x q[162]; }
cx q[9], q[8];
ccx q[8], q[6], q[162];
cx q[162], q[7];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[8], q[6]; }
if (c[2]) { x q[162]; }
cx q[9], q[8];
ccx q[9], q[7], q[162];
cx q[162], q[6];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[9], q[7]; }
if (c[2]) { x q[162]; }
swap q[8], q[9];
ccx q[1], q[2], q[164];
cx q[164], q[0];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[1], q[2]; }
if (c[4]) { x q[164]; }
cx q[1], q[0];
cx q[2], q[0];
ccx q[3], q[2], q[164];
cx q[164], q[1];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[3], q[2]; }
if (c[4]) { x q[164]; }
cx q[4], q[3];
ccx q[3], q[1], q[164];
cx q[164], q[2];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[3], q[1]; }
if (c[4]) { x q[164]; }
cx q[4], q[3];
ccx q[4], q[2], q[164];
cx q[164], q[1];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[4], q[2]; }
if (c[4]) { x q[164]; }
swap q[3], q[4];
ccx q[44], q[17], q[161];
cx q[161], q[16];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[44], q[17]; }
if (c[1]) { x q[161]; }
cx q[44], q[43];
ccx q[43], q[16], q[161];
cx q[161], q[17];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[43], q[16]; }
if (c[1]) { x q[161]; }
cx q[44], q[43];
ccx q[43], q[17], q[161];
cx q[161], q[16];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[43], q[17]; }
if (c[1]) { x q[161]; }
cx q[40], q[15];
cx q[42], q[41];
ccx q[41], q[16], q[160];
cx q[160], q[15];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[41], q[16]; }
if (c[0]) { x q[160]; }
cx q[42], q[41];
ccx q[42], q[17], q[160];
cx q[160], q[15];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[42], q[17]; }
if (c[0]) { x q[160]; }
cx q[41], q[16];
cx q[42], q[17];
ccx q[44], q[18], q[162];
cx q[162], q[19];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[44], q[18]; }
if (c[2]) { x q[162]; }
cx q[44], q[43];
ccx q[43], q[19], q[161];
cx q[161], q[18];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[43], q[19]; }
if (c[1]) { x q[161]; }
cx q[44], q[43];
ccx q[43], q[18], q[161];
cx q[161], q[19];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[43], q[18]; }
if (c[1]) { x q[161]; }
cx q[43], q[18];
cx q[44], q[19];
ccx q[9], q[17], q[160];
cx q[160], q[16];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[9], q[17]; }
if (c[0]) { x q[160]; }
cx q[9], q[8];
ccx q[8], q[16], q[160];
cx q[160], q[17];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[8], q[16]; }
if (c[0]) { x q[160]; }
cx q[9], q[8];
ccx q[8], q[17], q[160];
cx q[160], q[16];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[8], q[17]; }
if (c[0]) { x q[160]; }
cx q[5], q[15];
cx q[7], q[6];
ccx q[6], q[16], q[161];
cx q[161], q[15];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[6], q[16]; }
if (c[1]) { x q[161]; }
cx q[7], q[6];
ccx q[7], q[17], q[161];
cx q[161], q[15];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[7], q[17]; }
if (c[1]) { x q[161]; }
cx q[6], q[16];
cx q[7], q[17];
ccx q[9], q[18], q[162];
cx q[162], q[19];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[9], q[18]; }
if (c[2]) { x q[162]; }
cx q[9], q[8];
ccx q[8], q[19], q[160];
cx q[160], q[18];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[8], q[19]; }
if (c[0]) { x q[160]; }
cx q[9], q[8];
ccx q[8], q[18], q[160];
cx q[160], q[19];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[8], q[18]; }
if (c[0]) { x q[160]; }
cx q[8], q[18];
cx q[9], q[19];
ccx q[4], q[17], q[161];
cx q[161], q[16];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[4], q[17]; }
if (c[1]) { x q[161]; }
cx q[4], q[3];
ccx q[3], q[16], q[161];
cx q[161], q[17];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[3], q[16]; }
if (c[1]) { x q[161]; }
cx q[4], q[3];
ccx q[3], q[17], q[161];
cx q[161], q[16];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[3], q[17]; }
if (c[1]) { x q[161]; }
cx q[0], q[15];
cx q[2], q[1];
ccx q[1], q[16], q[160];
cx q[160], q[15];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[1], q[16]; }
if (c[0]) { x q[160]; }
cx q[2], q[1];
ccx q[2], q[17], q[160];
cx q[160], q[15];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[2], q[17]; }
if (c[0]) { x q[160]; }
cx q[1], q[16];
cx q[2], q[17];
ccx q[4], q[18], q[162];
cx q[162], q[19];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[4], q[18]; }
if (c[2]) { x q[162]; }
cx q[4], q[3];
ccx q[3], q[19], q[161];
cx q[161], q[18];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[3], q[19]; }
if (c[1]) { x q[161]; }
cx q[4], q[3];
ccx q[3], q[18], q[161];
cx q[161], q[19];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[3], q[18]; }
if (c[1]) { x q[161]; }
cx q[3], q[18];
cx q[4], q[19];
ccx q[1], q[2], q[160];
cx q[160], q[0];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[1], q[2]; }
if (c[0]) { x q[160]; }
cx q[1], q[0];
cx q[2], q[0];
ccx q[3], q[2], q[160];
cx q[160], q[1];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[3], q[2]; }
if (c[0]) { x q[160]; }
cx q[4], q[3];
ccx q[3], q[1], q[160];
cx q[160], q[2];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[3], q[1]; }
if (c[0]) { x q[160]; }
cx q[4], q[3];
ccx q[4], q[2], q[160];
cx q[160], q[1];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[4], q[2]; }
if (c[0]) { x q[160]; }
swap q[3], q[4];
ccx q[61], q[62], q[165];
cx q[165], q[60];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[61], q[62]; }
if (c[5]) { x q[165]; }
cx q[61], q[60];
cx q[62], q[60];
ccx q[63], q[62], q[165];
cx q[165], q[61];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[63], q[62]; }
if (c[5]) { x q[165]; }
cx q[64], q[63];
ccx q[63], q[61], q[165];
cx q[165], q[62];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[63], q[61]; }
if (c[5]) { x q[165]; }
cx q[64], q[63];
ccx q[64], q[62], q[165];
cx q[165], q[61];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[64], q[62]; }
if (c[5]) { x q[165]; }
swap q[63], q[64];
ccx q[26], q[27], q[166];
cx q[166], q[25];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[26], q[27]; }
if (c[6]) { x q[166]; }
cx q[26], q[25];
cx q[27], q[25];
ccx q[28], q[27], q[166];
cx q[166], q[26];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[28], q[27]; }
if (c[6]) { x q[166]; }
cx q[29], q[28];
ccx q[28], q[26], q[166];
cx q[166], q[27];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[28], q[26]; }
if (c[6]) { x q[166]; }
cx q[29], q[28];
ccx q[29], q[27], q[166];
cx q[166], q[26];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[29], q[27]; }
if (c[6]) { x q[166]; }
swap q[28], q[29];
ccx q[24], q[37], q[167];
cx q[167], q[36];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[24], q[37]; }
if (c[7]) { x q[167]; }
cx q[24], q[23];
ccx q[23], q[36], q[167];
cx q[167], q[37];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[23], q[36]; }
if (c[7]) { x q[167]; }
cx q[24], q[23];
ccx q[23], q[37], q[167];
cx q[167], q[36];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[23], q[37]; }
if (c[7]) { x q[167]; }
cx q[20], q[35];
cx q[22], q[21];
ccx q[21], q[36], q[168];
cx q[168], q[35];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[21], q[36]; }
if (c[8]) { x q[168]; }
cx q[22], q[21];
ccx q[22], q[37], q[168];
cx q[168], q[35];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[22], q[37]; }
if (c[8]) { x q[168]; }
cx q[21], q[36];
cx q[22], q[37];
ccx q[24], q[38], q[169];
cx q[169], q[39];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[24], q[38]; }
if (c[9]) { x q[169]; }
cx q[24], q[23];
ccx q[23], q[39], q[167];
cx q[167], q[38];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[23], q[39]; }
if (c[7]) { x q[167]; }
cx q[24], q[23];
ccx q[23], q[38], q[165];
cx q[165], q[39];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[23], q[38]; }
if (c[5]) { x q[165]; }
cx q[23], q[38];
cx q[24], q[39];
ccx q[29], q[37], q[168];
cx q[168], q[36];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[29], q[37]; }
if (c[8]) { x q[168]; }
cx q[29], q[28];
ccx q[28], q[36], q[168];
cx q[168], q[37];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[28], q[36]; }
if (c[8]) { x q[168]; }
cx q[29], q[28];
ccx q[28], q[37], q[168];
cx q[168], q[36];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[28], q[37]; }
if (c[8]) { x q[168]; }
cx q[25], q[35];
cx q[27], q[26];
ccx q[26], q[36], q[165];
cx q[165], q[35];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[26], q[36]; }
if (c[5]) { x q[165]; }
cx q[27], q[26];
ccx q[27], q[37], q[165];
cx q[165], q[35];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[27], q[37]; }
if (c[5]) { x q[165]; }
cx q[26], q[36];
cx q[27], q[37];
ccx q[29], q[38], q[166];
cx q[166], q[39];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[29], q[38]; }
if (c[6]) { x q[166]; }
cx q[29], q[28];
ccx q[28], q[39], q[166];
cx q[166], q[38];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[28], q[39]; }
if (c[6]) { x q[166]; }
cx q[29], q[28];
ccx q[28], q[38], q[164];
cx q[164], q[39];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[28], q[38]; }
if (c[4]) { x q[164]; }
cx q[28], q[38];
cx q[29], q[39];
ccx q[64], q[37], q[165];
cx q[165], q[36];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[64], q[37]; }
if (c[5]) { x q[165]; }
cx q[64], q[63];
ccx q[63], q[36], q[165];
cx q[165], q[37];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[63], q[36]; }
if (c[5]) { x q[165]; }
cx q[64], q[63];
ccx q[63], q[37], q[165];
cx q[165], q[36];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[63], q[37]; }
if (c[5]) { x q[165]; }
cx q[60], q[35];
cx q[62], q[61];
ccx q[61], q[36], q[164];
cx q[164], q[35];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[61], q[36]; }
if (c[4]) { x q[164]; }
cx q[62], q[61];
ccx q[62], q[37], q[164];
cx q[164], q[35];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[62], q[37]; }
if (c[4]) { x q[164]; }
cx q[61], q[36];
cx q[62], q[37];
ccx q[64], q[38], q[166];
cx q[166], q[39];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[64], q[38]; }
if (c[6]) { x q[166]; }
cx q[64], q[63];
ccx q[63], q[39], q[163];
cx q[163], q[38];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[63], q[39]; }
if (c[3]) { x q[163]; }
cx q[64], q[63];
ccx q[63], q[38], q[163];
cx q[163], q[39];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[63], q[38]; }
if (c[3]) { x q[163]; }
cx q[63], q[38];
cx q[64], q[39];
rz(0.11250000000000006) q[35];
cx q[38], q[35];
cx q[36], q[35];
rz(-0.11250000000000004) q[35];
cx q[36], q[35];
cx q[38], q[35];
cx q[38], q[35];
cx q[37], q[35];
rz(-0.11249999999999981) q[35];
cx q[37], q[35];
cx q[38], q[35];
cx q[38], q[35];
cx q[37], q[35];
cx q[36], q[35];
rz(-0.11249999999999993) q[35];
cx q[36], q[35];
cx q[37], q[35];
cx q[38], q[35];
cx q[39], q[35];
rz(-0.3375000000000002) q[35];
cx q[39], q[35];
cx q[39], q[35];
cx q[38], q[35];
cx q[36], q[35];
rz(-0.11250000000000002) q[35];
cx q[36], q[35];
cx q[38], q[35];
cx q[39], q[35];
cx q[39], q[35];
cx q[38], q[35];
cx q[37], q[35];
rz(-0.11249999999999999) q[35];
cx q[37], q[35];
cx q[38], q[35];
cx q[39], q[35];
cx q[39], q[35];
cx q[38], q[35];
cx q[37], q[35];
cx q[36], q[35];
rz(-0.1124999999999999) q[35];
cx q[36], q[35];
cx q[37], q[35];
cx q[38], q[35];
cx q[39], q[35];
ccx q[61], q[62], q[164];
cx q[164], q[60];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[61], q[62]; }
if (c[4]) { x q[164]; }
cx q[61], q[60];
cx q[62], q[60];
ccx q[63], q[62], q[164];
cx q[164], q[61];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[63], q[62]; }
if (c[4]) { x q[164]; }
cx q[64], q[63];
ccx q[63], q[61], q[164];
cx q[164], q[62];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[63], q[61]; }
if (c[4]) { x q[164]; }
cx q[64], q[63];
ccx q[64], q[62], q[164];
cx q[164], q[61];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[64], q[62]; }
if (c[4]) { x q[164]; }
swap q[63], q[64];
ccx q[26], q[27], q[168];
cx q[168], q[25];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[26], q[27]; }
if (c[8]) { x q[168]; }
cx q[26], q[25];
cx q[27], q[25];
ccx q[28], q[27], q[168];
cx q[168], q[26];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[28], q[27]; }
if (c[8]) { x q[168]; }
cx q[29], q[28];
ccx q[28], q[26], q[168];
cx q[168], q[27];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[28], q[26]; }
if (c[8]) { x q[168]; }
cx q[29], q[28];
ccx q[29], q[27], q[165];
cx q[165], q[26];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[29], q[27]; }
if (c[5]) { x q[165]; }
swap q[28], q[29];
ccx q[21], q[22], q[167];
cx q[167], q[20];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[21], q[22]; }
if (c[7]) { x q[167]; }
cx q[21], q[20];
cx q[22], q[20];
ccx q[23], q[22], q[167];
cx q[167], q[21];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[23], q[22]; }
if (c[7]) { x q[167]; }
cx q[24], q[23];
ccx q[23], q[21], q[167];
cx q[167], q[22];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[23], q[21]; }
if (c[7]) { x q[167]; }
cx q[24], q[23];
ccx q[24], q[22], q[167];
cx q[167], q[21];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[24], q[22]; }
if (c[7]) { x q[167]; }
swap q[23], q[24];
ccx q[64], q[37], q[164];
cx q[164], q[36];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[64], q[37]; }
if (c[4]) { x q[164]; }
cx q[64], q[63];
ccx q[63], q[36], q[164];
cx q[164], q[37];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[63], q[36]; }
if (c[4]) { x q[164]; }
cx q[64], q[63];
ccx q[63], q[37], q[164];
cx q[164], q[36];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[63], q[37]; }
if (c[4]) { x q[164]; }
cx q[60], q[35];
cx q[62], q[61];
ccx q[61], q[36], q[163];
cx q[163], q[35];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[61], q[36]; }
if (c[3]) { x q[163]; }
cx q[62], q[61];
ccx q[62], q[37], q[163];
cx q[163], q[35];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[62], q[37]; }
if (c[3]) { x q[163]; }
cx q[61], q[36];
cx q[62], q[37];
ccx q[64], q[38], q[165];
cx q[165], q[39];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[64], q[38]; }
if (c[5]) { x q[165]; }
cx q[64], q[63];
ccx q[63], q[39], q[164];
cx q[164], q[38];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[63], q[39]; }
if (c[4]) { x q[164]; }
cx q[64], q[63];
ccx q[63], q[38], q[164];
cx q[164], q[39];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[63], q[38]; }
if (c[4]) { x q[164]; }
cx q[63], q[38];
cx q[64], q[39];
ccx q[29], q[37], q[163];
cx q[163], q[36];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[29], q[37]; }
if (c[3]) { x q[163]; }
cx q[29], q[28];
ccx q[28], q[36], q[163];
cx q[163], q[37];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[28], q[36]; }
if (c[3]) { x q[163]; }
cx q[29], q[28];
ccx q[28], q[37], q[163];
cx q[163], q[36];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[28], q[37]; }
if (c[3]) { x q[163]; }
cx q[25], q[35];
cx q[27], q[26];
ccx q[26], q[36], q[164];
cx q[164], q[35];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[26], q[36]; }
if (c[4]) { x q[164]; }
cx q[27], q[26];
ccx q[27], q[37], q[164];
cx q[164], q[35];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[27], q[37]; }
if (c[4]) { x q[164]; }
cx q[26], q[36];
cx q[27], q[37];
ccx q[29], q[38], q[165];
cx q[165], q[39];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[29], q[38]; }
if (c[5]) { x q[165]; }
cx q[29], q[28];
ccx q[28], q[39], q[163];
cx q[163], q[38];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[28], q[39]; }
if (c[3]) { x q[163]; }
cx q[29], q[28];
ccx q[28], q[38], q[163];
cx q[163], q[39];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[28], q[38]; }
if (c[3]) { x q[163]; }
cx q[28], q[38];
cx q[29], q[39];
ccx q[24], q[37], q[164];
cx q[164], q[36];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[24], q[37]; }
if (c[4]) { x q[164]; }
cx q[24], q[23];
ccx q[23], q[36], q[164];
cx q[164], q[37];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[23], q[36]; }
if (c[4]) { x q[164]; }
cx q[24], q[23];
ccx q[23], q[37], q[164];
cx q[164], q[36];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[23], q[37]; }
if (c[4]) { x q[164]; }
cx q[20], q[35];
cx q[22], q[21];
ccx q[21], q[36], q[163];
cx q[163], q[35];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[21], q[36]; }
if (c[3]) { x q[163]; }
cx q[22], q[21];
ccx q[22], q[37], q[163];
cx q[163], q[35];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[22], q[37]; }
if (c[3]) { x q[163]; }
cx q[21], q[36];
cx q[22], q[37];
ccx q[24], q[38], q[165];
cx q[165], q[39];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[24], q[38]; }
if (c[5]) { x q[165]; }
cx q[24], q[23];
ccx q[23], q[39], q[162];
cx q[162], q[38];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[23], q[39]; }
if (c[2]) { x q[162]; }
cx q[24], q[23];
ccx q[23], q[38], q[162];
cx q[162], q[39];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[23], q[38]; }
if (c[2]) { x q[162]; }
cx q[23], q[38];
cx q[24], q[39];
ccx q[21], q[22], q[163];
cx q[163], q[20];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[21], q[22]; }
if (c[3]) { x q[163]; }
cx q[21], q[20];
cx q[22], q[20];
ccx q[23], q[22], q[163];
cx q[163], q[21];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[23], q[22]; }
if (c[3]) { x q[163]; }
cx q[24], q[23];
ccx q[23], q[21], q[163];
cx q[163], q[22];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[23], q[21]; }
if (c[3]) { x q[163]; }
cx q[24], q[23];
ccx q[24], q[22], q[163];
cx q[163], q[21];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[24], q[22]; }
if (c[3]) { x q[163]; }
swap q[23], q[24];
ccx q[91], q[92], q[170];
cx q[170], q[90];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[91], q[92]; }
if (c[10]) { x q[170]; }
cx q[91], q[90];
cx q[92], q[90];
ccx q[93], q[92], q[170];
cx q[170], q[91];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[93], q[92]; }
if (c[10]) { x q[170]; }
cx q[94], q[93];
ccx q[93], q[91], q[170];
cx q[170], q[92];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[93], q[91]; }
if (c[10]) { x q[170]; }
cx q[94], q[93];
ccx q[94], q[92], q[169];
cx q[169], q[91];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[94], q[92]; }
if (c[9]) { x q[169]; }
swap q[93], q[94];
ccx q[56], q[57], q[171];
cx q[171], q[55];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[56], q[57]; }
if (c[11]) { x q[171]; }
cx q[56], q[55];
cx q[57], q[55];
ccx q[58], q[57], q[171];
cx q[171], q[56];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[58], q[57]; }
if (c[11]) { x q[171]; }
cx q[59], q[58];
ccx q[58], q[56], q[171];
cx q[171], q[57];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[58], q[56]; }
if (c[11]) { x q[171]; }
cx q[59], q[58];
ccx q[59], q[57], q[170];
cx q[170], q[56];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[59], q[57]; }
if (c[10]) { x q[170]; }
swap q[58], q[59];
ccx q[54], q[67], q[172];
cx q[172], q[66];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[54], q[67]; }
if (c[12]) { x q[172]; }
cx q[54], q[53];
ccx q[53], q[66], q[172];
cx q[172], q[67];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[53], q[66]; }
if (c[12]) { x q[172]; }
cx q[54], q[53];
ccx q[53], q[67], q[172];
cx q[172], q[66];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[53], q[67]; }
if (c[12]) { x q[172]; }
cx q[50], q[65];
cx q[52], q[51];
ccx q[51], q[66], q[173];
cx q[173], q[65];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[51], q[66]; }
if (c[13]) { x q[173]; }
cx q[52], q[51];
ccx q[52], q[67], q[173];
cx q[173], q[65];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[52], q[67]; }
if (c[13]) { x q[173]; }
cx q[51], q[66];
cx q[52], q[67];
ccx q[54], q[68], q[174];
cx q[174], q[69];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[54], q[68]; }
if (c[14]) { x q[174]; }
cx q[54], q[53];
ccx q[53], q[69], q[171];
cx q[171], q[68];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[53], q[69]; }
if (c[11]) { x q[171]; }
cx q[54], q[53];
ccx q[53], q[68], q[169];
cx q[169], q[69];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[53], q[68]; }
if (c[9]) { x q[169]; }
cx q[53], q[68];
cx q[54], q[69];
ccx q[59], q[67], q[173];
cx q[173], q[66];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[59], q[67]; }
if (c[13]) { x q[173]; }
cx q[59], q[58];
ccx q[58], q[66], q[173];
cx q[173], q[67];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[58], q[66]; }
if (c[13]) { x q[173]; }
cx q[59], q[58];
ccx q[58], q[67], q[173];
cx q[173], q[66];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[58], q[67]; }
if (c[13]) { x q[173]; }
cx q[55], q[65];
cx q[57], q[56];
ccx q[56], q[66], q[169];
cx q[169], q[65];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[56], q[66]; }
if (c[9]) { x q[169]; }
cx q[57], q[56];
ccx q[57], q[67], q[169];
cx q[169], q[65];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[57], q[67]; }
if (c[9]) { x q[169]; }
cx q[56], q[66];
cx q[57], q[67];
ccx q[59], q[68], q[170];
cx q[170], q[69];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[59], q[68]; }
if (c[10]) { x q[170]; }
cx q[59], q[58];
ccx q[58], q[69], q[170];
cx q[170], q[68];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[58], q[69]; }
if (c[10]) { x q[170]; }
cx q[59], q[58];
ccx q[58], q[68], q[167];
cx q[167], q[69];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[58], q[68]; }
if (c[7]) { x q[167]; }
cx q[58], q[68];
cx q[59], q[69];
ccx q[94], q[67], q[169];
cx q[169], q[66];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[94], q[67]; }
if (c[9]) { x q[169]; }
cx q[94], q[93];
ccx q[93], q[66], q[169];
cx q[169], q[67];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[93], q[66]; }
if (c[9]) { x q[169]; }
cx q[94], q[93];
ccx q[93], q[67], q[169];
cx q[169], q[66];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[93], q[67]; }
if (c[9]) { x q[169]; }
cx q[90], q[65];
cx q[92], q[91];
ccx q[91], q[66], q[167];
cx q[167], q[65];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[91], q[66]; }
if (c[7]) { x q[167]; }
cx q[92], q[91];
ccx q[92], q[67], q[167];
cx q[167], q[65];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[92], q[67]; }
if (c[7]) { x q[167]; }
cx q[91], q[66];
cx q[92], q[67];
ccx q[94], q[68], q[170];
cx q[170], q[69];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[94], q[68]; }
if (c[10]) { x q[170]; }
cx q[94], q[93];
ccx q[93], q[69], q[166];
cx q[166], q[68];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[93], q[69]; }
if (c[6]) { x q[166]; }
cx q[94], q[93];
ccx q[93], q[68], q[166];
cx q[166], q[69];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[93], q[68]; }
if (c[6]) { x q[166]; }
cx q[93], q[68];
cx q[94], q[69];
rz(0.11250000000000006) q[65];
cx q[68], q[65];
cx q[66], q[65];
rz(-0.11250000000000004) q[65];
cx q[66], q[65];
cx q[68], q[65];
cx q[68], q[65];
cx q[67], q[65];
rz(-0.11249999999999981) q[65];
cx q[67], q[65];
cx q[68], q[65];
cx q[68], q[65];
cx q[67], q[65];
cx q[66], q[65];
rz(-0.11249999999999993) q[65];
cx q[66], q[65];
cx q[67], q[65];
cx q[68], q[65];
cx q[69], q[65];
rz(-0.3375000000000002) q[65];
cx q[69], q[65];
cx q[69], q[65];
cx q[68], q[65];
cx q[66], q[65];
rz(-0.11250000000000002) q[65];
cx q[66], q[65];
cx q[68], q[65];
cx q[69], q[65];
cx q[69], q[65];
cx q[68], q[65];
cx q[67], q[65];
rz(-0.11249999999999999) q[65];
cx q[67], q[65];
cx q[68], q[65];
cx q[69], q[65];
cx q[69], q[65];
cx q[68], q[65];
cx q[67], q[65];
cx q[66], q[65];
rz(-0.1124999999999999) q[65];
cx q[66], q[65];
cx q[67], q[65];
cx q[68], q[65];
cx q[69], q[65];
ccx q[91], q[92], q[167];
cx q[167], q[90];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[91], q[92]; }
if (c[7]) { x q[167]; }
cx q[91], q[90];
cx q[92], q[90];
ccx q[93], q[92], q[167];
cx q[167], q[91];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[93], q[92]; }
if (c[7]) { x q[167]; }
cx q[94], q[93];
ccx q[93], q[91], q[167];
cx q[167], q[92];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[93], q[91]; }
if (c[7]) { x q[167]; }
cx q[94], q[93];
ccx q[94], q[92], q[167];
cx q[167], q[91];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[94], q[92]; }
if (c[7]) { x q[167]; }
swap q[93], q[94];
ccx q[56], q[57], q[173];
cx q[173], q[55];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[56], q[57]; }
if (c[13]) { x q[173]; }
cx q[56], q[55];
cx q[57], q[55];
ccx q[58], q[57], q[173];
cx q[173], q[56];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[58], q[57]; }
if (c[13]) { x q[173]; }
cx q[59], q[58];
ccx q[58], q[56], q[173];
cx q[173], q[57];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[58], q[56]; }
if (c[13]) { x q[173]; }
cx q[59], q[58];
ccx q[59], q[57], q[168];
cx q[168], q[56];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[59], q[57]; }
if (c[8]) { x q[168]; }
swap q[58], q[59];
ccx q[51], q[52], q[171];
cx q[171], q[50];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[51], q[52]; }
if (c[11]) { x q[171]; }
cx q[51], q[50];
cx q[52], q[50];
ccx q[53], q[52], q[171];
cx q[171], q[51];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[53], q[52]; }
if (c[11]) { x q[171]; }
cx q[54], q[53];
ccx q[53], q[51], q[171];
cx q[171], q[52];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[53], q[51]; }
if (c[11]) { x q[171]; }
cx q[54], q[53];
ccx q[54], q[52], q[171];
cx q[171], q[51];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[54], q[52]; }
if (c[11]) { x q[171]; }
swap q[53], q[54];
ccx q[94], q[67], q[167];
cx q[167], q[66];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[94], q[67]; }
if (c[7]) { x q[167]; }
cx q[94], q[93];
ccx q[93], q[66], q[167];
cx q[167], q[67];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[93], q[66]; }
if (c[7]) { x q[167]; }
cx q[94], q[93];
ccx q[93], q[67], q[167];
cx q[167], q[66];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[93], q[67]; }
if (c[7]) { x q[167]; }
cx q[90], q[65];
cx q[92], q[91];
ccx q[91], q[66], q[166];
cx q[166], q[65];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[91], q[66]; }
if (c[6]) { x q[166]; }
cx q[92], q[91];
ccx q[92], q[67], q[166];
cx q[166], q[65];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[92], q[67]; }
if (c[6]) { x q[166]; }
cx q[91], q[66];
cx q[92], q[67];
ccx q[94], q[68], q[168];
cx q[168], q[69];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[94], q[68]; }
if (c[8]) { x q[168]; }
cx q[94], q[93];
ccx q[93], q[69], q[167];
cx q[167], q[68];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[93], q[69]; }
if (c[7]) { x q[167]; }
cx q[94], q[93];
ccx q[93], q[68], q[167];
cx q[167], q[69];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[93], q[68]; }
if (c[7]) { x q[167]; }
cx q[93], q[68];
cx q[94], q[69];
ccx q[59], q[67], q[166];
cx q[166], q[66];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[59], q[67]; }
if (c[6]) { x q[166]; }
cx q[59], q[58];
ccx q[58], q[66], q[166];
cx q[166], q[67];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[58], q[66]; }
if (c[6]) { x q[166]; }
cx q[59], q[58];
ccx q[58], q[67], q[166];
cx q[166], q[66];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[58], q[67]; }
if (c[6]) { x q[166]; }
cx q[55], q[65];
cx q[57], q[56];
ccx q[56], q[66], q[167];
cx q[167], q[65];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[56], q[66]; }
if (c[7]) { x q[167]; }
cx q[57], q[56];
ccx q[57], q[67], q[167];
cx q[167], q[65];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[57], q[67]; }
if (c[7]) { x q[167]; }
cx q[56], q[66];
cx q[57], q[67];
ccx q[59], q[68], q[168];
cx q[168], q[69];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[59], q[68]; }
if (c[8]) { x q[168]; }
cx q[59], q[58];
ccx q[58], q[69], q[166];
cx q[166], q[68];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[58], q[69]; }
if (c[6]) { x q[166]; }
cx q[59], q[58];
ccx q[58], q[68], q[166];
cx q[166], q[69];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[58], q[68]; }
if (c[6]) { x q[166]; }
cx q[58], q[68];
cx q[59], q[69];
ccx q[54], q[67], q[167];
cx q[167], q[66];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[54], q[67]; }
if (c[7]) { x q[167]; }
cx q[54], q[53];
ccx q[53], q[66], q[167];
cx q[167], q[67];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[53], q[66]; }
if (c[7]) { x q[167]; }
cx q[54], q[53];
ccx q[53], q[67], q[167];
cx q[167], q[66];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[53], q[67]; }
if (c[7]) { x q[167]; }
cx q[50], q[65];
cx q[52], q[51];
ccx q[51], q[66], q[166];
cx q[166], q[65];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[51], q[66]; }
if (c[6]) { x q[166]; }
cx q[52], q[51];
ccx q[52], q[67], q[166];
cx q[166], q[65];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[52], q[67]; }
if (c[6]) { x q[166]; }
cx q[51], q[66];
cx q[52], q[67];
ccx q[54], q[68], q[168];
cx q[168], q[69];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[54], q[68]; }
if (c[8]) { x q[168]; }
cx q[54], q[53];
ccx q[53], q[69], q[164];
cx q[164], q[68];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[53], q[69]; }
if (c[4]) { x q[164]; }
cx q[54], q[53];
ccx q[53], q[68], q[164];
cx q[164], q[69];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[53], q[68]; }
if (c[4]) { x q[164]; }
cx q[53], q[68];
cx q[54], q[69];
ccx q[51], q[52], q[166];
cx q[166], q[50];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[51], q[52]; }
if (c[6]) { x q[166]; }
cx q[51], q[50];
cx q[52], q[50];
ccx q[53], q[52], q[166];
cx q[166], q[51];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[53], q[52]; }
if (c[6]) { x q[166]; }
cx q[54], q[53];
ccx q[53], q[51], q[166];
cx q[166], q[52];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[53], q[51]; }
if (c[6]) { x q[166]; }
cx q[54], q[53];
ccx q[54], q[52], q[166];
cx q[166], q[51];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[54], q[52]; }
if (c[6]) { x q[166]; }
swap q[53], q[54];
ccx q[111], q[112], q[175];
cx q[175], q[110];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[111], q[112]; }
if (c[15]) { x q[175]; }
cx q[111], q[110];
cx q[112], q[110];
ccx q[113], q[112], q[175];
cx q[175], q[111];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[113], q[112]; }
if (c[15]) { x q[175]; }
cx q[114], q[113];
ccx q[113], q[111], q[175];
cx q[175], q[112];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[113], q[111]; }
if (c[15]) { x q[175]; }
cx q[114], q[113];
ccx q[114], q[112], q[172];
cx q[172], q[111];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[114], q[112]; }
if (c[12]) { x q[172]; }
swap q[113], q[114];
ccx q[76], q[77], q[174];
cx q[174], q[75];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[76], q[77]; }
if (c[14]) { x q[174]; }
cx q[76], q[75];
cx q[77], q[75];
ccx q[78], q[77], q[172];
cx q[172], q[76];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[78], q[77]; }
if (c[12]) { x q[172]; }
cx q[79], q[78];
ccx q[78], q[76], q[172];
cx q[172], q[77];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[78], q[76]; }
if (c[12]) { x q[172]; }
cx q[79], q[78];
ccx q[79], q[77], q[172];
cx q[172], q[76];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[79], q[77]; }
if (c[12]) { x q[172]; }
swap q[78], q[79];
ccx q[74], q[47], q[175];
cx q[175], q[46];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[74], q[47]; }
if (c[15]) { x q[175]; }
cx q[74], q[73];
ccx q[73], q[46], q[174];
cx q[174], q[47];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[73], q[46]; }
if (c[14]) { x q[174]; }
cx q[74], q[73];
ccx q[73], q[47], q[174];
cx q[174], q[46];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[73], q[47]; }
if (c[14]) { x q[174]; }
cx q[70], q[45];
cx q[72], q[71];
ccx q[71], q[46], q[175];
cx q[175], q[45];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[71], q[46]; }
if (c[15]) { x q[175]; }
cx q[72], q[71];
ccx q[72], q[47], q[175];
cx q[175], q[45];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[72], q[47]; }
if (c[15]) { x q[175]; }
cx q[71], q[46];
cx q[72], q[47];
ccx q[74], q[48], q[174];
cx q[174], q[49];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[74], q[48]; }
if (c[14]) { x q[174]; }
cx q[74], q[73];
ccx q[73], q[49], q[172];
cx q[172], q[48];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[73], q[49]; }
if (c[12]) { x q[172]; }
cx q[74], q[73];
ccx q[73], q[48], q[172];
cx q[172], q[49];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[73], q[48]; }
if (c[12]) { x q[172]; }
cx q[73], q[48];
cx q[74], q[49];
ccx q[79], q[47], q[175];
cx q[175], q[46];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[79], q[47]; }
if (c[15]) { x q[175]; }
cx q[79], q[78];
ccx q[78], q[46], q[171];
cx q[171], q[47];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[78], q[46]; }
if (c[11]) { x q[171]; }
cx q[79], q[78];
ccx q[78], q[47], q[171];
cx q[171], q[46];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[78], q[47]; }
if (c[11]) { x q[171]; }
cx q[75], q[45];
cx q[77], q[76];
ccx q[76], q[46], q[172];
cx q[172], q[45];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[76], q[46]; }
if (c[12]) { x q[172]; }
cx q[77], q[76];
ccx q[77], q[47], q[172];
cx q[172], q[45];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[77], q[47]; }
if (c[12]) { x q[172]; }
cx q[76], q[46];
cx q[77], q[47];
ccx q[79], q[48], q[175];
cx q[175], q[49];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[79], q[48]; }
if (c[15]) { x q[175]; }
cx q[79], q[78];
ccx q[78], q[49], q[171];
cx q[171], q[48];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[78], q[49]; }
if (c[11]) { x q[171]; }
cx q[79], q[78];
ccx q[78], q[48], q[171];
cx q[171], q[49];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[78], q[48]; }
if (c[11]) { x q[171]; }
cx q[78], q[48];
cx q[79], q[49];
ccx q[114], q[47], q[169];
cx q[169], q[46];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[114], q[47]; }
if (c[9]) { x q[169]; }
cx q[114], q[113];
ccx q[113], q[46], q[169];
cx q[169], q[47];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[113], q[46]; }
if (c[9]) { x q[169]; }
cx q[114], q[113];
ccx q[113], q[47], q[169];
cx q[169], q[46];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[113], q[47]; }
if (c[9]) { x q[169]; }
cx q[110], q[45];
cx q[112], q[111];
ccx q[111], q[46], q[171];
cx q[171], q[45];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[111], q[46]; }
if (c[11]) { x q[171]; }
cx q[112], q[111];
ccx q[112], q[47], q[171];
cx q[171], q[45];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[112], q[47]; }
if (c[11]) { x q[171]; }
cx q[111], q[46];
cx q[112], q[47];
ccx q[114], q[48], q[170];
cx q[170], q[49];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[114], q[48]; }
if (c[10]) { x q[170]; }
cx q[114], q[113];
ccx q[113], q[49], q[169];
cx q[169], q[48];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[113], q[49]; }
if (c[9]) { x q[169]; }
cx q[114], q[113];
ccx q[113], q[48], q[169];
cx q[169], q[49];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[113], q[48]; }
if (c[9]) { x q[169]; }
cx q[113], q[48];
cx q[114], q[49];
rz(0.11250000000000006) q[45];
cx q[48], q[45];
cx q[46], q[45];
rz(-0.11250000000000004) q[45];
cx q[46], q[45];
cx q[48], q[45];
cx q[48], q[45];
cx q[47], q[45];
rz(-0.11249999999999981) q[45];
cx q[47], q[45];
cx q[48], q[45];
cx q[48], q[45];
cx q[47], q[45];
cx q[46], q[45];
rz(-0.11249999999999993) q[45];
cx q[46], q[45];
cx q[47], q[45];
cx q[48], q[45];
cx q[49], q[45];
rz(-0.3375000000000002) q[45];
cx q[49], q[45];
cx q[49], q[45];
cx q[48], q[45];
cx q[46], q[45];
rz(-0.11250000000000002) q[45];
cx q[46], q[45];
cx q[48], q[45];
cx q[49], q[45];
cx q[49], q[45];
cx q[48], q[45];
cx q[47], q[45];
rz(-0.11249999999999999) q[45];
cx q[47], q[45];
cx q[48], q[45];
cx q[49], q[45];
cx q[49], q[45];
cx q[48], q[45];
cx q[47], q[45];
cx q[46], q[45];
rz(-0.1124999999999999) q[45];
cx q[46], q[45];
cx q[47], q[45];
cx q[48], q[45];
cx q[49], q[45];
ccx q[111], q[112], q[171];
cx q[171], q[110];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[111], q[112]; }
if (c[11]) { x q[171]; }
cx q[111], q[110];
cx q[112], q[110];
ccx q[113], q[112], q[171];
cx q[171], q[111];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[113], q[112]; }
if (c[11]) { x q[171]; }
cx q[114], q[113];
ccx q[113], q[111], q[171];
cx q[171], q[112];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[113], q[111]; }
if (c[11]) { x q[171]; }
cx q[114], q[113];
ccx q[114], q[112], q[171];
cx q[171], q[111];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[114], q[112]; }
if (c[11]) { x q[171]; }
swap q[113], q[114];
ccx q[76], q[77], q[172];
cx q[172], q[75];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[76], q[77]; }
if (c[12]) { x q[172]; }
cx q[76], q[75];
cx q[77], q[75];
ccx q[78], q[77], q[172];
cx q[172], q[76];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[78], q[77]; }
if (c[12]) { x q[172]; }
cx q[79], q[78];
ccx q[78], q[76], q[172];
cx q[172], q[77];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[78], q[76]; }
if (c[12]) { x q[172]; }
cx q[79], q[78];
ccx q[79], q[77], q[170];
cx q[170], q[76];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[79], q[77]; }
if (c[10]) { x q[170]; }
swap q[78], q[79];
ccx q[71], q[72], q[174];
cx q[174], q[70];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[71], q[72]; }
if (c[14]) { x q[174]; }
cx q[71], q[70];
cx q[72], q[70];
ccx q[73], q[72], q[174];
cx q[174], q[71];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[73], q[72]; }
if (c[14]) { x q[174]; }
cx q[74], q[73];
ccx q[73], q[71], q[174];
cx q[174], q[72];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[73], q[71]; }
if (c[14]) { x q[174]; }
cx q[74], q[73];
ccx q[74], q[72], q[174];
cx q[174], q[71];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[74], q[72]; }
if (c[14]) { x q[174]; }
swap q[73], q[74];
ccx q[114], q[47], q[171];
cx q[171], q[46];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[114], q[47]; }
if (c[11]) { x q[171]; }
cx q[114], q[113];
ccx q[113], q[46], q[171];
cx q[171], q[47];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[113], q[46]; }
if (c[11]) { x q[171]; }
cx q[114], q[113];
ccx q[113], q[47], q[171];
cx q[171], q[46];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[113], q[47]; }
if (c[11]) { x q[171]; }
cx q[110], q[45];
cx q[112], q[111];
ccx q[111], q[46], q[169];
cx q[169], q[45];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[111], q[46]; }
if (c[9]) { x q[169]; }
cx q[112], q[111];
ccx q[112], q[47], q[169];
cx q[169], q[45];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[112], q[47]; }
if (c[9]) { x q[169]; }
cx q[111], q[46];
cx q[112], q[47];
ccx q[114], q[48], q[170];
cx q[170], q[49];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[114], q[48]; }
if (c[10]) { x q[170]; }
cx q[114], q[113];
ccx q[113], q[49], q[170];
cx q[170], q[48];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[113], q[49]; }
if (c[10]) { x q[170]; }
cx q[114], q[113];
ccx q[113], q[48], q[170];
cx q[170], q[49];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[113], q[48]; }
if (c[10]) { x q[170]; }
cx q[113], q[48];
cx q[114], q[49];
ccx q[79], q[47], q[169];
cx q[169], q[46];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[79], q[47]; }
if (c[9]) { x q[169]; }
cx q[79], q[78];
ccx q[78], q[46], q[169];
cx q[169], q[47];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[78], q[46]; }
if (c[9]) { x q[169]; }
cx q[79], q[78];
ccx q[78], q[47], q[169];
cx q[169], q[46];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[78], q[47]; }
if (c[9]) { x q[169]; }
cx q[75], q[45];
cx q[77], q[76];
ccx q[76], q[46], q[170];
cx q[170], q[45];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[76], q[46]; }
if (c[10]) { x q[170]; }
cx q[77], q[76];
ccx q[77], q[47], q[170];
cx q[170], q[45];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[77], q[47]; }
if (c[10]) { x q[170]; }
cx q[76], q[46];
cx q[77], q[47];
ccx q[79], q[48], q[171];
cx q[171], q[49];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[79], q[48]; }
if (c[11]) { x q[171]; }
cx q[79], q[78];
ccx q[78], q[49], q[169];
cx q[169], q[48];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[78], q[49]; }
if (c[9]) { x q[169]; }
cx q[79], q[78];
ccx q[78], q[48], q[169];
cx q[169], q[49];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[78], q[48]; }
if (c[9]) { x q[169]; }
cx q[78], q[48];
cx q[79], q[49];
ccx q[74], q[47], q[165];
cx q[165], q[46];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[74], q[47]; }
if (c[5]) { x q[165]; }
cx q[74], q[73];
ccx q[73], q[46], q[165];
cx q[165], q[47];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[73], q[46]; }
if (c[5]) { x q[165]; }
cx q[74], q[73];
ccx q[73], q[47], q[161];
cx q[161], q[46];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[73], q[47]; }
if (c[1]) { x q[161]; }
cx q[70], q[45];
cx q[72], q[71];
ccx q[71], q[46], q[162];
cx q[162], q[45];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[71], q[46]; }
if (c[2]) { x q[162]; }
cx q[72], q[71];
ccx q[72], q[47], q[162];
cx q[162], q[45];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[72], q[47]; }
if (c[2]) { x q[162]; }
cx q[71], q[46];
cx q[72], q[47];
ccx q[74], q[48], q[164];
cx q[164], q[49];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[74], q[48]; }
if (c[4]) { x q[164]; }
cx q[74], q[73];
ccx q[73], q[49], q[161];
cx q[161], q[48];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[73], q[49]; }
if (c[1]) { x q[161]; }
cx q[74], q[73];
ccx q[73], q[48], q[161];
cx q[161], q[49];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[73], q[48]; }
if (c[1]) { x q[161]; }
cx q[73], q[48];
cx q[74], q[49];
ccx q[71], q[72], q[162];
cx q[162], q[70];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[71], q[72]; }
if (c[2]) { x q[162]; }
cx q[71], q[70];
cx q[72], q[70];
ccx q[73], q[72], q[160];
cx q[160], q[71];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[73], q[72]; }
if (c[0]) { x q[160]; }
cx q[74], q[73];
ccx q[73], q[71], q[160];
cx q[160], q[72];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[73], q[71]; }
if (c[0]) { x q[160]; }
cx q[74], q[73];
ccx q[74], q[72], q[160];
cx q[160], q[71];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[74], q[72]; }
if (c[0]) { x q[160]; }
swap q[73], q[74];
ccx q[121], q[122], q[175];
cx q[175], q[120];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[121], q[122]; }
if (c[15]) { x q[175]; }
cx q[121], q[120];
cx q[122], q[120];
ccx q[123], q[122], q[175];
cx q[175], q[121];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[123], q[122]; }
if (c[15]) { x q[175]; }
cx q[124], q[123];
ccx q[123], q[121], q[175];
cx q[175], q[122];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[123], q[121]; }
if (c[15]) { x q[175]; }
cx q[124], q[123];
ccx q[124], q[122], q[175];
cx q[175], q[121];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[124], q[122]; }
if (c[15]) { x q[175]; }
swap q[123], q[124];
ccx q[86], q[87], q[173];
cx q[173], q[85];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[86], q[87]; }
if (c[13]) { x q[173]; }
cx q[86], q[85];
cx q[87], q[85];
ccx q[88], q[87], q[173];
cx q[173], q[86];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[88], q[87]; }
if (c[13]) { x q[173]; }
cx q[89], q[88];
ccx q[88], q[86], q[173];
cx q[173], q[87];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[88], q[86]; }
if (c[13]) { x q[173]; }
cx q[89], q[88];
ccx q[89], q[87], q[172];
cx q[172], q[86];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[89], q[87]; }
if (c[12]) { x q[172]; }
swap q[88], q[89];
ccx q[84], q[97], q[174];
cx q[174], q[96];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[84], q[97]; }
if (c[14]) { x q[174]; }
cx q[84], q[83];
ccx q[83], q[96], q[174];
cx q[174], q[97];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[83], q[96]; }
if (c[14]) { x q[174]; }
cx q[84], q[83];
ccx q[83], q[97], q[174];
cx q[174], q[96];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[83], q[97]; }
if (c[14]) { x q[174]; }
cx q[80], q[95];
cx q[82], q[81];
ccx q[81], q[96], q[175];
cx q[175], q[95];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[81], q[96]; }
if (c[15]) { x q[175]; }
cx q[82], q[81];
ccx q[82], q[97], q[175];
cx q[175], q[95];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[82], q[97]; }
if (c[15]) { x q[175]; }
cx q[81], q[96];
cx q[82], q[97];
ccx q[84], q[98], q[173];
cx q[173], q[99];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[84], q[98]; }
if (c[13]) { x q[173]; }
cx q[84], q[83];
ccx q[83], q[99], q[172];
cx q[172], q[98];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[83], q[99]; }
if (c[12]) { x q[172]; }
cx q[84], q[83];
ccx q[83], q[98], q[172];
cx q[172], q[99];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[83], q[98]; }
if (c[12]) { x q[172]; }
cx q[83], q[98];
cx q[84], q[99];
ccx q[89], q[97], q[175];
cx q[175], q[96];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[89], q[97]; }
if (c[15]) { x q[175]; }
cx q[89], q[88];
ccx q[88], q[96], q[175];
cx q[175], q[97];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[88], q[96]; }
if (c[15]) { x q[175]; }
cx q[89], q[88];
ccx q[88], q[97], q[175];
cx q[175], q[96];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[88], q[97]; }
if (c[15]) { x q[175]; }
cx q[85], q[95];
cx q[87], q[86];
ccx q[86], q[96], q[172];
cx q[172], q[95];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[86], q[96]; }
if (c[12]) { x q[172]; }
cx q[87], q[86];
ccx q[87], q[97], q[172];
cx q[172], q[95];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[87], q[97]; }
if (c[12]) { x q[172]; }
cx q[86], q[96];
cx q[87], q[97];
ccx q[89], q[98], q[173];
cx q[173], q[99];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[89], q[98]; }
if (c[13]) { x q[173]; }
cx q[89], q[88];
ccx q[88], q[99], q[173];
cx q[173], q[98];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[88], q[99]; }
if (c[13]) { x q[173]; }
cx q[89], q[88];
ccx q[88], q[98], q[173];
cx q[173], q[99];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[88], q[98]; }
if (c[13]) { x q[173]; }
cx q[88], q[98];
cx q[89], q[99];
ccx q[124], q[97], q[172];
cx q[172], q[96];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[124], q[97]; }
if (c[12]) { x q[172]; }
cx q[124], q[123];
ccx q[123], q[96], q[172];
cx q[172], q[97];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[123], q[96]; }
if (c[12]) { x q[172]; }
cx q[124], q[123];
ccx q[123], q[97], q[172];
cx q[172], q[96];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[123], q[97]; }
if (c[12]) { x q[172]; }
cx q[120], q[95];
cx q[122], q[121];
ccx q[121], q[96], q[173];
cx q[173], q[95];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[121], q[96]; }
if (c[13]) { x q[173]; }
cx q[122], q[121];
ccx q[122], q[97], q[173];
cx q[173], q[95];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[122], q[97]; }
if (c[13]) { x q[173]; }
cx q[121], q[96];
cx q[122], q[97];
ccx q[124], q[98], q[175];
cx q[175], q[99];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[124], q[98]; }
if (c[15]) { x q[175]; }
cx q[124], q[123];
ccx q[123], q[99], q[172];
cx q[172], q[98];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[123], q[99]; }
if (c[12]) { x q[172]; }
cx q[124], q[123];
ccx q[123], q[98], q[172];
cx q[172], q[99];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[123], q[98]; }
if (c[12]) { x q[172]; }
cx q[123], q[98];
cx q[124], q[99];
rz(0.11250000000000006) q[95];
cx q[98], q[95];
cx q[96], q[95];
rz(-0.11250000000000004) q[95];
cx q[96], q[95];
cx q[98], q[95];
cx q[98], q[95];
cx q[97], q[95];
rz(-0.11249999999999981) q[95];
cx q[97], q[95];
cx q[98], q[95];
cx q[98], q[95];
cx q[97], q[95];
cx q[96], q[95];
rz(-0.11249999999999993) q[95];
cx q[96], q[95];
cx q[97], q[95];
cx q[98], q[95];
cx q[99], q[95];
rz(-0.3375000000000002) q[95];
cx q[99], q[95];
cx q[99], q[95];
cx q[98], q[95];
cx q[96], q[95];
rz(-0.11250000000000002) q[95];
cx q[96], q[95];
cx q[98], q[95];
cx q[99], q[95];
cx q[99], q[95];
cx q[98], q[95];
cx q[97], q[95];
rz(-0.11249999999999999) q[95];
cx q[97], q[95];
cx q[98], q[95];
cx q[99], q[95];
cx q[99], q[95];
cx q[98], q[95];
cx q[97], q[95];
cx q[96], q[95];
rz(-0.1124999999999999) q[95];
cx q[96], q[95];
cx q[97], q[95];
cx q[98], q[95];
cx q[99], q[95];
ccx q[121], q[122], q[173];
cx q[173], q[120];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[121], q[122]; }
if (c[13]) { x q[173]; }
cx q[121], q[120];
cx q[122], q[120];
ccx q[123], q[122], q[173];
cx q[173], q[121];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[123], q[122]; }
if (c[13]) { x q[173]; }
cx q[124], q[123];
ccx q[123], q[121], q[173];
cx q[173], q[122];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[123], q[121]; }
if (c[13]) { x q[173]; }
cx q[124], q[123];
ccx q[124], q[122], q[173];
cx q[173], q[121];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[124], q[122]; }
if (c[13]) { x q[173]; }
swap q[123], q[124];
ccx q[86], q[87], q[174];
cx q[174], q[85];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[86], q[87]; }
if (c[14]) { x q[174]; }
cx q[86], q[85];
cx q[87], q[85];
ccx q[88], q[87], q[174];
cx q[174], q[86];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[88], q[87]; }
if (c[14]) { x q[174]; }
cx q[89], q[88];
ccx q[88], q[86], q[174];
cx q[174], q[87];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[88], q[86]; }
if (c[14]) { x q[174]; }
cx q[89], q[88];
ccx q[89], q[87], q[174];
cx q[174], q[86];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[89], q[87]; }
if (c[14]) { x q[174]; }
swap q[88], q[89];
ccx q[81], q[82], q[175];
cx q[175], q[80];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[81], q[82]; }
if (c[15]) { x q[175]; }
cx q[81], q[80];
cx q[82], q[80];
ccx q[83], q[82], q[174];
cx q[174], q[81];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[83], q[82]; }
if (c[14]) { x q[174]; }
cx q[84], q[83];
ccx q[83], q[81], q[172];
cx q[172], q[82];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[83], q[81]; }
if (c[12]) { x q[172]; }
cx q[84], q[83];
ccx q[84], q[82], q[172];
cx q[172], q[81];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[84], q[82]; }
if (c[12]) { x q[172]; }
swap q[83], q[84];
ccx q[124], q[97], q[167];
cx q[167], q[96];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[124], q[97]; }
if (c[7]) { x q[167]; }
cx q[124], q[123];
ccx q[123], q[96], q[167];
cx q[167], q[97];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[123], q[96]; }
if (c[7]) { x q[167]; }
cx q[124], q[123];
ccx q[123], q[97], q[165];
cx q[165], q[96];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[123], q[97]; }
if (c[5]) { x q[165]; }
cx q[120], q[95];
cx q[122], q[121];
ccx q[121], q[96], q[167];
cx q[167], q[95];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[121], q[96]; }
if (c[7]) { x q[167]; }
cx q[122], q[121];
ccx q[122], q[97], q[167];
cx q[167], q[95];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[122], q[97]; }
if (c[7]) { x q[167]; }
cx q[121], q[96];
cx q[122], q[97];
ccx q[124], q[98], q[169];
cx q[169], q[99];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[124], q[98]; }
if (c[9]) { x q[169]; }
cx q[124], q[123];
ccx q[123], q[99], q[164];
cx q[164], q[98];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[123], q[99]; }
if (c[4]) { x q[164]; }
cx q[124], q[123];
ccx q[123], q[98], q[164];
cx q[164], q[99];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[123], q[98]; }
if (c[4]) { x q[164]; }
cx q[123], q[98];
cx q[124], q[99];
ccx q[89], q[97], q[167];
cx q[167], q[96];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[89], q[97]; }
if (c[7]) { x q[167]; }
cx q[89], q[88];
ccx q[88], q[96], q[162];
cx q[162], q[97];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[88], q[96]; }
if (c[2]) { x q[162]; }
cx q[89], q[88];
ccx q[88], q[97], q[162];
cx q[162], q[96];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[88], q[97]; }
if (c[2]) { x q[162]; }
cx q[85], q[95];
cx q[87], q[86];
ccx q[86], q[96], q[163];
cx q[163], q[95];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[86], q[96]; }
if (c[3]) { x q[163]; }
cx q[87], q[86];
ccx q[87], q[97], q[163];
cx q[163], q[95];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[87], q[97]; }
if (c[3]) { x q[163]; }
cx q[86], q[96];
cx q[87], q[97];
ccx q[89], q[98], q[166];
cx q[166], q[99];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[89], q[98]; }
if (c[6]) { x q[166]; }
cx q[89], q[88];
ccx q[88], q[99], q[162];
cx q[162], q[98];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[88], q[99]; }
if (c[2]) { x q[162]; }
cx q[89], q[88];
ccx q[88], q[98], q[160];
cx q[160], q[99];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[88], q[98]; }
if (c[0]) { x q[160]; }
cx q[88], q[98];
cx q[89], q[99];
ccx q[84], q[97], q[163];
cx q[163], q[96];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[84], q[97]; }
if (c[3]) { x q[163]; }
cx q[84], q[83];
ccx q[83], q[96], q[163];
cx q[163], q[97];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[83], q[96]; }
if (c[3]) { x q[163]; }
cx q[84], q[83];
ccx q[83], q[97], q[163];
cx q[163], q[96];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[83], q[97]; }
if (c[3]) { x q[163]; }
cx q[80], q[95];
cx q[82], q[81];
ccx q[81], q[96], q[160];
cx q[160], q[95];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[81], q[96]; }
if (c[0]) { x q[160]; }
cx q[82], q[81];
ccx q[82], q[97], q[160];
cx q[160], q[95];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[82], q[97]; }
if (c[0]) { x q[160]; }
cx q[81], q[96];
cx q[82], q[97];
ccx q[84], q[98], q[162];
cx q[162], q[99];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[84], q[98]; }
if (c[2]) { x q[162]; }
cx q[84], q[83];
ccx q[83], q[99], q[162];
cx q[162], q[98];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[83], q[99]; }
if (c[2]) { x q[162]; }
cx q[84], q[83];
ccx q[83], q[98], q[162];
cx q[162], q[99];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[83], q[98]; }
if (c[2]) { x q[162]; }
cx q[83], q[98];
cx q[84], q[99];
ccx q[81], q[82], q[160];
cx q[160], q[80];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[81], q[82]; }
if (c[0]) { x q[160]; }
cx q[81], q[80];
cx q[82], q[80];
ccx q[83], q[82], q[160];
cx q[160], q[81];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[83], q[82]; }
if (c[0]) { x q[160]; }
cx q[84], q[83];
ccx q[83], q[81], q[160];
cx q[160], q[82];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[83], q[81]; }
if (c[0]) { x q[160]; }
cx q[84], q[83];
ccx q[84], q[82], q[160];
cx q[160], q[81];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[84], q[82]; }
if (c[0]) { x q[160]; }
swap q[83], q[84];
ccx q[141], q[142], q[175];
cx q[175], q[140];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[141], q[142]; }
if (c[15]) { x q[175]; }
cx q[141], q[140];
cx q[142], q[140];
ccx q[143], q[142], q[174];
cx q[174], q[141];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[143], q[142]; }
if (c[14]) { x q[174]; }
cx q[144], q[143];
ccx q[143], q[141], q[174];
cx q[174], q[142];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[143], q[141]; }
if (c[14]) { x q[174]; }
cx q[144], q[143];
ccx q[144], q[142], q[172];
cx q[172], q[141];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[144], q[142]; }
if (c[12]) { x q[172]; }
swap q[143], q[144];
ccx q[106], q[107], q[175];
cx q[175], q[105];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[106], q[107]; }
if (c[15]) { x q[175]; }
cx q[106], q[105];
cx q[107], q[105];
ccx q[108], q[107], q[175];
cx q[175], q[106];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[108], q[107]; }
if (c[15]) { x q[175]; }
cx q[109], q[108];
ccx q[108], q[106], q[174];
cx q[174], q[107];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[108], q[106]; }
if (c[14]) { x q[174]; }
cx q[109], q[108];
ccx q[109], q[107], q[172];
cx q[172], q[106];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[109], q[107]; }
if (c[12]) { x q[172]; }
swap q[108], q[109];
ccx q[104], q[117], q[175];
cx q[175], q[116];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[104], q[117]; }
if (c[15]) { x q[175]; }
cx q[104], q[103];
ccx q[103], q[116], q[174];
cx q[174], q[117];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[103], q[116]; }
if (c[14]) { x q[174]; }
cx q[104], q[103];
ccx q[103], q[117], q[172];
cx q[172], q[116];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[103], q[117]; }
if (c[12]) { x q[172]; }
cx q[100], q[115];
cx q[102], q[101];
ccx q[101], q[116], q[174];
cx q[174], q[115];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[101], q[116]; }
if (c[14]) { x q[174]; }
cx q[102], q[101];
ccx q[102], q[117], q[174];
cx q[174], q[115];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[102], q[117]; }
if (c[14]) { x q[174]; }
cx q[101], q[116];
cx q[102], q[117];
ccx q[104], q[118], q[173];
cx q[173], q[119];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[104], q[118]; }
if (c[13]) { x q[173]; }
cx q[104], q[103];
ccx q[103], q[119], q[172];
cx q[172], q[118];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[103], q[119]; }
if (c[12]) { x q[172]; }
cx q[104], q[103];
ccx q[103], q[118], q[172];
cx q[172], q[119];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[103], q[118]; }
if (c[12]) { x q[172]; }
cx q[103], q[118];
cx q[104], q[119];
ccx q[109], q[117], q[174];
cx q[174], q[116];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[109], q[117]; }
if (c[14]) { x q[174]; }
cx q[109], q[108];
ccx q[108], q[116], q[174];
cx q[174], q[117];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[108], q[116]; }
if (c[14]) { x q[174]; }
cx q[109], q[108];
ccx q[108], q[117], q[174];
cx q[174], q[116];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[108], q[117]; }
if (c[14]) { x q[174]; }
cx q[105], q[115];
cx q[107], q[106];
ccx q[106], q[116], q[172];
cx q[172], q[115];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[106], q[116]; }
if (c[12]) { x q[172]; }
cx q[107], q[106];
ccx q[107], q[117], q[172];
cx q[172], q[115];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[107], q[117]; }
if (c[12]) { x q[172]; }
cx q[106], q[116];
cx q[107], q[117];
ccx q[109], q[118], q[173];
cx q[173], q[119];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[109], q[118]; }
if (c[13]) { x q[173]; }
cx q[109], q[108];
ccx q[108], q[119], q[173];
cx q[173], q[118];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[108], q[119]; }
if (c[13]) { x q[173]; }
cx q[109], q[108];
ccx q[108], q[118], q[173];
cx q[173], q[119];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[108], q[118]; }
if (c[13]) { x q[173]; }
cx q[108], q[118];
cx q[109], q[119];
ccx q[144], q[117], q[172];
cx q[172], q[116];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[144], q[117]; }
if (c[12]) { x q[172]; }
cx q[144], q[143];
ccx q[143], q[116], q[172];
cx q[172], q[117];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[143], q[116]; }
if (c[12]) { x q[172]; }
cx q[144], q[143];
ccx q[143], q[117], q[172];
cx q[172], q[116];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[143], q[117]; }
if (c[12]) { x q[172]; }
cx q[140], q[115];
cx q[142], q[141];
ccx q[141], q[116], q[173];
cx q[173], q[115];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[141], q[116]; }
if (c[13]) { x q[173]; }
cx q[142], q[141];
ccx q[142], q[117], q[173];
cx q[173], q[115];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[142], q[117]; }
if (c[13]) { x q[173]; }
cx q[141], q[116];
cx q[142], q[117];
ccx q[144], q[118], q[174];
cx q[174], q[119];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[144], q[118]; }
if (c[14]) { x q[174]; }
cx q[144], q[143];
ccx q[143], q[119], q[172];
cx q[172], q[118];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[143], q[119]; }
if (c[12]) { x q[172]; }
cx q[144], q[143];
ccx q[143], q[118], q[172];
cx q[172], q[119];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[143], q[118]; }
if (c[12]) { x q[172]; }
cx q[143], q[118];
cx q[144], q[119];
rz(0.11250000000000006) q[115];
cx q[118], q[115];
cx q[116], q[115];
rz(-0.11250000000000004) q[115];
cx q[116], q[115];
cx q[118], q[115];
cx q[118], q[115];
cx q[117], q[115];
rz(-0.11249999999999981) q[115];
cx q[117], q[115];
cx q[118], q[115];
cx q[118], q[115];
cx q[117], q[115];
cx q[116], q[115];
rz(-0.11249999999999993) q[115];
cx q[116], q[115];
cx q[117], q[115];
cx q[118], q[115];
cx q[119], q[115];
rz(-0.3375000000000002) q[115];
cx q[119], q[115];
cx q[119], q[115];
cx q[118], q[115];
cx q[116], q[115];
rz(-0.11250000000000002) q[115];
cx q[116], q[115];
cx q[118], q[115];
cx q[119], q[115];
cx q[119], q[115];
cx q[118], q[115];
cx q[117], q[115];
rz(-0.11249999999999999) q[115];
cx q[117], q[115];
cx q[118], q[115];
cx q[119], q[115];
cx q[119], q[115];
cx q[118], q[115];
cx q[117], q[115];
cx q[116], q[115];
rz(-0.1124999999999999) q[115];
cx q[116], q[115];
cx q[117], q[115];
cx q[118], q[115];
cx q[119], q[115];
ccx q[141], q[142], q[173];
cx q[173], q[140];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[141], q[142]; }
if (c[13]) { x q[173]; }
cx q[141], q[140];
cx q[142], q[140];
ccx q[143], q[142], q[173];
cx q[173], q[141];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[143], q[142]; }
if (c[13]) { x q[173]; }
cx q[144], q[143];
ccx q[143], q[141], q[173];
cx q[173], q[142];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[143], q[141]; }
if (c[13]) { x q[173]; }
cx q[144], q[143];
ccx q[144], q[142], q[173];
cx q[173], q[141];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[144], q[142]; }
if (c[13]) { x q[173]; }
swap q[143], q[144];
ccx q[106], q[107], q[175];
cx q[175], q[105];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[106], q[107]; }
if (c[15]) { x q[175]; }
cx q[106], q[105];
cx q[107], q[105];
ccx q[108], q[107], q[175];
cx q[175], q[106];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[108], q[107]; }
if (c[15]) { x q[175]; }
cx q[109], q[108];
ccx q[108], q[106], q[175];
cx q[175], q[107];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[108], q[106]; }
if (c[15]) { x q[175]; }
cx q[109], q[108];
ccx q[109], q[107], q[174];
cx q[174], q[106];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[109], q[107]; }
if (c[14]) { x q[174]; }
swap q[108], q[109];
ccx q[101], q[102], q[175];
cx q[175], q[100];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[101], q[102]; }
if (c[15]) { x q[175]; }
cx q[101], q[100];
cx q[102], q[100];
ccx q[103], q[102], q[174];
cx q[174], q[101];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[103], q[102]; }
if (c[14]) { x q[174]; }
cx q[104], q[103];
ccx q[103], q[101], q[172];
cx q[172], q[102];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[103], q[101]; }
if (c[12]) { x q[172]; }
cx q[104], q[103];
ccx q[104], q[102], q[172];
cx q[172], q[101];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[104], q[102]; }
if (c[12]) { x q[172]; }
swap q[103], q[104];
ccx q[144], q[117], q[162];
cx q[162], q[116];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[144], q[117]; }
if (c[2]) { x q[162]; }
cx q[144], q[143];
ccx q[143], q[116], q[162];
cx q[162], q[117];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[143], q[116]; }
if (c[2]) { x q[162]; }
cx q[144], q[143];
ccx q[143], q[117], q[162];
cx q[162], q[116];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[143], q[117]; }
if (c[2]) { x q[162]; }
cx q[140], q[115];
cx q[142], q[141];
ccx q[141], q[116], q[160];
cx q[160], q[115];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[141], q[116]; }
if (c[0]) { x q[160]; }
cx q[142], q[141];
ccx q[142], q[117], q[160];
cx q[160], q[115];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[142], q[117]; }
if (c[0]) { x q[160]; }
cx q[141], q[116];
cx q[142], q[117];
ccx q[144], q[118], q[163];
cx q[163], q[119];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[144], q[118]; }
if (c[3]) { x q[163]; }
cx q[144], q[143];
ccx q[143], q[119], q[162];
cx q[162], q[118];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[143], q[119]; }
if (c[2]) { x q[162]; }
cx q[144], q[143];
ccx q[143], q[118], q[162];
cx q[162], q[119];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[143], q[118]; }
if (c[2]) { x q[162]; }
cx q[143], q[118];
cx q[144], q[119];
ccx q[109], q[117], q[160];
cx q[160], q[116];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[109], q[117]; }
if (c[0]) { x q[160]; }
cx q[109], q[108];
ccx q[108], q[116], q[160];
cx q[160], q[117];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[108], q[116]; }
if (c[0]) { x q[160]; }
cx q[109], q[108];
ccx q[108], q[117], q[160];
cx q[160], q[116];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[108], q[117]; }
if (c[0]) { x q[160]; }
cx q[105], q[115];
cx q[107], q[106];
ccx q[106], q[116], q[162];
cx q[162], q[115];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[106], q[116]; }
if (c[2]) { x q[162]; }
cx q[107], q[106];
ccx q[107], q[117], q[162];
cx q[162], q[115];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[107], q[117]; }
if (c[2]) { x q[162]; }
cx q[106], q[116];
cx q[107], q[117];
ccx q[109], q[118], q[163];
cx q[163], q[119];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[109], q[118]; }
if (c[3]) { x q[163]; }
cx q[109], q[108];
ccx q[108], q[119], q[160];
cx q[160], q[118];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[108], q[119]; }
if (c[0]) { x q[160]; }
cx q[109], q[108];
ccx q[108], q[118], q[160];
cx q[160], q[119];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[108], q[118]; }
if (c[0]) { x q[160]; }
cx q[108], q[118];
cx q[109], q[119];
ccx q[104], q[117], q[162];
cx q[162], q[116];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[104], q[117]; }
if (c[2]) { x q[162]; }
cx q[104], q[103];
ccx q[103], q[116], q[162];
cx q[162], q[117];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[103], q[116]; }
if (c[2]) { x q[162]; }
cx q[104], q[103];
ccx q[103], q[117], q[162];
cx q[162], q[116];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[103], q[117]; }
if (c[2]) { x q[162]; }
cx q[100], q[115];
cx q[102], q[101];
ccx q[101], q[116], q[160];
cx q[160], q[115];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[101], q[116]; }
if (c[0]) { x q[160]; }
cx q[102], q[101];
ccx q[102], q[117], q[160];
cx q[160], q[115];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[102], q[117]; }
if (c[0]) { x q[160]; }
cx q[101], q[116];
cx q[102], q[117];
ccx q[104], q[118], q[163];
cx q[163], q[119];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[104], q[118]; }
if (c[3]) { x q[163]; }
cx q[104], q[103];
ccx q[103], q[119], q[162];
cx q[162], q[118];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[103], q[119]; }
if (c[2]) { x q[162]; }
cx q[104], q[103];
ccx q[103], q[118], q[162];
cx q[162], q[119];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[103], q[118]; }
if (c[2]) { x q[162]; }
cx q[103], q[118];
cx q[104], q[119];
ccx q[101], q[102], q[160];
cx q[160], q[100];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[101], q[102]; }
if (c[0]) { x q[160]; }
cx q[101], q[100];
cx q[102], q[100];
ccx q[103], q[102], q[160];
cx q[160], q[101];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[103], q[102]; }
if (c[0]) { x q[160]; }
cx q[104], q[103];
ccx q[103], q[101], q[160];
cx q[160], q[102];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[103], q[101]; }
if (c[0]) { x q[160]; }
cx q[104], q[103];
ccx q[104], q[102], q[160];
cx q[160], q[101];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[104], q[102]; }
if (c[0]) { x q[160]; }
swap q[103], q[104];
ccx q[11], q[12], q[175];
cx q[175], q[10];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[11], q[12]; }
if (c[15]) { x q[175]; }
cx q[11], q[10];
cx q[12], q[10];
ccx q[13], q[12], q[174];
cx q[174], q[11];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[13], q[12]; }
if (c[14]) { x q[174]; }
cx q[14], q[13];
ccx q[13], q[11], q[174];
cx q[174], q[12];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[13], q[11]; }
if (c[14]) { x q[174]; }
cx q[14], q[13];
ccx q[14], q[12], q[172];
cx q[172], q[11];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[14], q[12]; }
if (c[12]) { x q[172]; }
swap q[13], q[14];
ccx q[136], q[137], q[175];
cx q[175], q[135];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[136], q[137]; }
if (c[15]) { x q[175]; }
cx q[136], q[135];
cx q[137], q[135];
ccx q[138], q[137], q[175];
cx q[175], q[136];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[138], q[137]; }
if (c[15]) { x q[175]; }
cx q[139], q[138];
ccx q[138], q[136], q[174];
cx q[174], q[137];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[138], q[136]; }
if (c[14]) { x q[174]; }
cx q[139], q[138];
ccx q[139], q[137], q[172];
cx q[172], q[136];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[139], q[137]; }
if (c[12]) { x q[172]; }
swap q[138], q[139];
ccx q[134], q[147], q[175];
cx q[175], q[146];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[134], q[147]; }
if (c[15]) { x q[175]; }
cx q[134], q[133];
ccx q[133], q[146], q[174];
cx q[174], q[147];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[133], q[146]; }
if (c[14]) { x q[174]; }
cx q[134], q[133];
ccx q[133], q[147], q[172];
cx q[172], q[146];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[133], q[147]; }
if (c[12]) { x q[172]; }
cx q[130], q[145];
cx q[132], q[131];
ccx q[131], q[146], q[174];
cx q[174], q[145];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[131], q[146]; }
if (c[14]) { x q[174]; }
cx q[132], q[131];
ccx q[132], q[147], q[174];
cx q[174], q[145];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[132], q[147]; }
if (c[14]) { x q[174]; }
cx q[131], q[146];
cx q[132], q[147];
ccx q[134], q[148], q[173];
cx q[173], q[149];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[134], q[148]; }
if (c[13]) { x q[173]; }
cx q[134], q[133];
ccx q[133], q[149], q[172];
cx q[172], q[148];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[133], q[149]; }
if (c[12]) { x q[172]; }
cx q[134], q[133];
ccx q[133], q[148], q[172];
cx q[172], q[149];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[133], q[148]; }
if (c[12]) { x q[172]; }
cx q[133], q[148];
cx q[134], q[149];
ccx q[139], q[147], q[174];
cx q[174], q[146];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[139], q[147]; }
if (c[14]) { x q[174]; }
cx q[139], q[138];
ccx q[138], q[146], q[174];
cx q[174], q[147];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[138], q[146]; }
if (c[14]) { x q[174]; }
cx q[139], q[138];
ccx q[138], q[147], q[174];
cx q[174], q[146];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[138], q[147]; }
if (c[14]) { x q[174]; }
cx q[135], q[145];
cx q[137], q[136];
ccx q[136], q[146], q[172];
cx q[172], q[145];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[136], q[146]; }
if (c[12]) { x q[172]; }
cx q[137], q[136];
ccx q[137], q[147], q[172];
cx q[172], q[145];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[137], q[147]; }
if (c[12]) { x q[172]; }
cx q[136], q[146];
cx q[137], q[147];
ccx q[139], q[148], q[173];
cx q[173], q[149];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[139], q[148]; }
if (c[13]) { x q[173]; }
cx q[139], q[138];
ccx q[138], q[149], q[173];
cx q[173], q[148];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[138], q[149]; }
if (c[13]) { x q[173]; }
cx q[139], q[138];
ccx q[138], q[148], q[173];
cx q[173], q[149];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[138], q[148]; }
if (c[13]) { x q[173]; }
cx q[138], q[148];
cx q[139], q[149];
ccx q[14], q[147], q[172];
cx q[172], q[146];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[14], q[147]; }
if (c[12]) { x q[172]; }
cx q[14], q[13];
ccx q[13], q[146], q[172];
cx q[172], q[147];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[13], q[146]; }
if (c[12]) { x q[172]; }
cx q[14], q[13];
ccx q[13], q[147], q[172];
cx q[172], q[146];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[13], q[147]; }
if (c[12]) { x q[172]; }
cx q[10], q[145];
cx q[12], q[11];
ccx q[11], q[146], q[173];
cx q[173], q[145];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[11], q[146]; }
if (c[13]) { x q[173]; }
cx q[12], q[11];
ccx q[12], q[147], q[173];
cx q[173], q[145];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[12], q[147]; }
if (c[13]) { x q[173]; }
cx q[11], q[146];
cx q[12], q[147];
ccx q[14], q[148], q[174];
cx q[174], q[149];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[14], q[148]; }
if (c[14]) { x q[174]; }
cx q[14], q[13];
ccx q[13], q[149], q[172];
cx q[172], q[148];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[13], q[149]; }
if (c[12]) { x q[172]; }
cx q[14], q[13];
ccx q[13], q[148], q[172];
cx q[172], q[149];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[13], q[148]; }
if (c[12]) { x q[172]; }
cx q[13], q[148];
cx q[14], q[149];
rz(0.11250000000000006) q[145];
cx q[148], q[145];
cx q[146], q[145];
rz(-0.11250000000000004) q[145];
cx q[146], q[145];
cx q[148], q[145];
cx q[148], q[145];
cx q[147], q[145];
rz(-0.11249999999999981) q[145];
cx q[147], q[145];
cx q[148], q[145];
cx q[148], q[145];
cx q[147], q[145];
cx q[146], q[145];
rz(-0.11249999999999993) q[145];
cx q[146], q[145];
cx q[147], q[145];
cx q[148], q[145];
cx q[149], q[145];
rz(-0.3375000000000002) q[145];
cx q[149], q[145];
cx q[149], q[145];
cx q[148], q[145];
cx q[146], q[145];
rz(-0.11250000000000002) q[145];
cx q[146], q[145];
cx q[148], q[145];
cx q[149], q[145];
cx q[149], q[145];
cx q[148], q[145];
cx q[147], q[145];
rz(-0.11249999999999999) q[145];
cx q[147], q[145];
cx q[148], q[145];
cx q[149], q[145];
cx q[149], q[145];
cx q[148], q[145];
cx q[147], q[145];
cx q[146], q[145];
rz(-0.1124999999999999) q[145];
cx q[146], q[145];
cx q[147], q[145];
cx q[148], q[145];
cx q[149], q[145];
ccx q[11], q[12], q[173];
cx q[173], q[10];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[11], q[12]; }
if (c[13]) { x q[173]; }
cx q[11], q[10];
cx q[12], q[10];
ccx q[13], q[12], q[173];
cx q[173], q[11];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[13], q[12]; }
if (c[13]) { x q[173]; }
cx q[14], q[13];
ccx q[13], q[11], q[173];
cx q[173], q[12];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[13], q[11]; }
if (c[13]) { x q[173]; }
cx q[14], q[13];
ccx q[14], q[12], q[173];
cx q[173], q[11];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[14], q[12]; }
if (c[13]) { x q[173]; }
swap q[13], q[14];
ccx q[136], q[137], q[175];
cx q[175], q[135];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[136], q[137]; }
if (c[15]) { x q[175]; }
cx q[136], q[135];
cx q[137], q[135];
ccx q[138], q[137], q[175];
cx q[175], q[136];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[138], q[137]; }
if (c[15]) { x q[175]; }
cx q[139], q[138];
ccx q[138], q[136], q[175];
cx q[175], q[137];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[138], q[136]; }
if (c[15]) { x q[175]; }
cx q[139], q[138];
ccx q[139], q[137], q[174];
cx q[174], q[136];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[139], q[137]; }
if (c[14]) { x q[174]; }
swap q[138], q[139];
ccx q[131], q[132], q[175];
cx q[175], q[130];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[131], q[132]; }
if (c[15]) { x q[175]; }
cx q[131], q[130];
cx q[132], q[130];
ccx q[133], q[132], q[174];
cx q[174], q[131];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[133], q[132]; }
if (c[14]) { x q[174]; }
cx q[134], q[133];
ccx q[133], q[131], q[172];
cx q[172], q[132];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[133], q[131]; }
if (c[12]) { x q[172]; }
cx q[134], q[133];
ccx q[134], q[132], q[172];
cx q[172], q[131];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[134], q[132]; }
if (c[12]) { x q[172]; }
swap q[133], q[134];
ccx q[14], q[147], q[162];
cx q[162], q[146];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[14], q[147]; }
if (c[2]) { x q[162]; }
cx q[14], q[13];
ccx q[13], q[146], q[162];
cx q[162], q[147];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[13], q[146]; }
if (c[2]) { x q[162]; }
cx q[14], q[13];
ccx q[13], q[147], q[162];
cx q[162], q[146];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[13], q[147]; }
if (c[2]) { x q[162]; }
cx q[10], q[145];
cx q[12], q[11];
ccx q[11], q[146], q[160];
cx q[160], q[145];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[11], q[146]; }
if (c[0]) { x q[160]; }
cx q[12], q[11];
ccx q[12], q[147], q[160];
cx q[160], q[145];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[12], q[147]; }
if (c[0]) { x q[160]; }
cx q[11], q[146];
cx q[12], q[147];
ccx q[14], q[148], q[163];
cx q[163], q[149];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[14], q[148]; }
if (c[3]) { x q[163]; }
cx q[14], q[13];
ccx q[13], q[149], q[162];
cx q[162], q[148];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[13], q[149]; }
if (c[2]) { x q[162]; }
cx q[14], q[13];
ccx q[13], q[148], q[162];
cx q[162], q[149];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[13], q[148]; }
if (c[2]) { x q[162]; }
cx q[13], q[148];
cx q[14], q[149];
ccx q[139], q[147], q[160];
cx q[160], q[146];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[139], q[147]; }
if (c[0]) { x q[160]; }
cx q[139], q[138];
ccx q[138], q[146], q[160];
cx q[160], q[147];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[138], q[146]; }
if (c[0]) { x q[160]; }
cx q[139], q[138];
ccx q[138], q[147], q[160];
cx q[160], q[146];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[138], q[147]; }
if (c[0]) { x q[160]; }
cx q[135], q[145];
cx q[137], q[136];
ccx q[136], q[146], q[162];
cx q[162], q[145];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[136], q[146]; }
if (c[2]) { x q[162]; }
cx q[137], q[136];
ccx q[137], q[147], q[162];
cx q[162], q[145];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[137], q[147]; }
if (c[2]) { x q[162]; }
cx q[136], q[146];
cx q[137], q[147];
ccx q[139], q[148], q[163];
cx q[163], q[149];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[139], q[148]; }
if (c[3]) { x q[163]; }
cx q[139], q[138];
ccx q[138], q[149], q[160];
cx q[160], q[148];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[138], q[149]; }
if (c[0]) { x q[160]; }
cx q[139], q[138];
ccx q[138], q[148], q[160];
cx q[160], q[149];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[138], q[148]; }
if (c[0]) { x q[160]; }
cx q[138], q[148];
cx q[139], q[149];
ccx q[134], q[147], q[162];
cx q[162], q[146];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[134], q[147]; }
if (c[2]) { x q[162]; }
cx q[134], q[133];
ccx q[133], q[146], q[162];
cx q[162], q[147];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[133], q[146]; }
if (c[2]) { x q[162]; }
cx q[134], q[133];
ccx q[133], q[147], q[162];
cx q[162], q[146];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[133], q[147]; }
if (c[2]) { x q[162]; }
cx q[130], q[145];
cx q[132], q[131];
ccx q[131], q[146], q[160];
cx q[160], q[145];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[131], q[146]; }
if (c[0]) { x q[160]; }
cx q[132], q[131];
ccx q[132], q[147], q[160];
cx q[160], q[145];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[132], q[147]; }
if (c[0]) { x q[160]; }
cx q[131], q[146];
cx q[132], q[147];
ccx q[134], q[148], q[163];
cx q[163], q[149];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[134], q[148]; }
if (c[3]) { x q[163]; }
cx q[134], q[133];
ccx q[133], q[149], q[162];
cx q[162], q[148];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[133], q[149]; }
if (c[2]) { x q[162]; }
cx q[134], q[133];
ccx q[133], q[148], q[162];
cx q[162], q[149];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[133], q[148]; }
if (c[2]) { x q[162]; }
cx q[133], q[148];
cx q[134], q[149];
ccx q[131], q[132], q[160];
cx q[160], q[130];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[131], q[132]; }
if (c[0]) { x q[160]; }
cx q[131], q[130];
cx q[132], q[130];
ccx q[133], q[132], q[160];
cx q[160], q[131];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[133], q[132]; }
if (c[0]) { x q[160]; }
cx q[134], q[133];
ccx q[133], q[131], q[160];
cx q[160], q[132];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[133], q[131]; }
if (c[0]) { x q[160]; }
cx q[134], q[133];
ccx q[134], q[132], q[160];
cx q[160], q[131];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[134], q[132]; }
if (c[0]) { x q[160]; }
swap q[133], q[134];
ccx q[31], q[32], q[175];
cx q[175], q[30];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[31], q[32]; }
if (c[15]) { x q[175]; }
cx q[31], q[30];
cx q[32], q[30];
ccx q[33], q[32], q[174];
cx q[174], q[31];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[33], q[32]; }
if (c[14]) { x q[174]; }
cx q[34], q[33];
ccx q[33], q[31], q[174];
cx q[174], q[32];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[33], q[31]; }
if (c[14]) { x q[174]; }
cx q[34], q[33];
ccx q[34], q[32], q[172];
cx q[172], q[31];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[34], q[32]; }
if (c[12]) { x q[172]; }
swap q[33], q[34];
ccx q[156], q[157], q[175];
cx q[175], q[155];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[156], q[157]; }
if (c[15]) { x q[175]; }
cx q[156], q[155];
cx q[157], q[155];
ccx q[158], q[157], q[175];
cx q[175], q[156];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[158], q[157]; }
if (c[15]) { x q[175]; }
cx q[159], q[158];
ccx q[158], q[156], q[174];
cx q[174], q[157];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[158], q[156]; }
if (c[14]) { x q[174]; }
cx q[159], q[158];
ccx q[159], q[157], q[172];
cx q[172], q[156];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[159], q[157]; }
if (c[12]) { x q[172]; }
swap q[158], q[159];
ccx q[154], q[127], q[175];
cx q[175], q[126];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[154], q[127]; }
if (c[15]) { x q[175]; }
cx q[154], q[153];
ccx q[153], q[126], q[174];
cx q[174], q[127];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[153], q[126]; }
if (c[14]) { x q[174]; }
cx q[154], q[153];
ccx q[153], q[127], q[172];
cx q[172], q[126];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[153], q[127]; }
if (c[12]) { x q[172]; }
cx q[150], q[125];
cx q[152], q[151];
ccx q[151], q[126], q[174];
cx q[174], q[125];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[151], q[126]; }
if (c[14]) { x q[174]; }
cx q[152], q[151];
ccx q[152], q[127], q[174];
cx q[174], q[125];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[152], q[127]; }
if (c[14]) { x q[174]; }
cx q[151], q[126];
cx q[152], q[127];
ccx q[154], q[128], q[173];
cx q[173], q[129];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[154], q[128]; }
if (c[13]) { x q[173]; }
cx q[154], q[153];
ccx q[153], q[129], q[172];
cx q[172], q[128];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[153], q[129]; }
if (c[12]) { x q[172]; }
cx q[154], q[153];
ccx q[153], q[128], q[172];
cx q[172], q[129];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[153], q[128]; }
if (c[12]) { x q[172]; }
cx q[153], q[128];
cx q[154], q[129];
ccx q[159], q[127], q[174];
cx q[174], q[126];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[159], q[127]; }
if (c[14]) { x q[174]; }
cx q[159], q[158];
ccx q[158], q[126], q[174];
cx q[174], q[127];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[158], q[126]; }
if (c[14]) { x q[174]; }
cx q[159], q[158];
ccx q[158], q[127], q[174];
cx q[174], q[126];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[158], q[127]; }
if (c[14]) { x q[174]; }
cx q[155], q[125];
cx q[157], q[156];
ccx q[156], q[126], q[172];
cx q[172], q[125];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[156], q[126]; }
if (c[12]) { x q[172]; }
cx q[157], q[156];
ccx q[157], q[127], q[172];
cx q[172], q[125];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[157], q[127]; }
if (c[12]) { x q[172]; }
cx q[156], q[126];
cx q[157], q[127];
ccx q[159], q[128], q[173];
cx q[173], q[129];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[159], q[128]; }
if (c[13]) { x q[173]; }
cx q[159], q[158];
ccx q[158], q[129], q[173];
cx q[173], q[128];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[158], q[129]; }
if (c[13]) { x q[173]; }
cx q[159], q[158];
ccx q[158], q[128], q[173];
cx q[173], q[129];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[158], q[128]; }
if (c[13]) { x q[173]; }
cx q[158], q[128];
cx q[159], q[129];
ccx q[34], q[127], q[172];
cx q[172], q[126];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[34], q[127]; }
if (c[12]) { x q[172]; }
cx q[34], q[33];
ccx q[33], q[126], q[172];
cx q[172], q[127];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[33], q[126]; }
if (c[12]) { x q[172]; }
cx q[34], q[33];
ccx q[33], q[127], q[172];
cx q[172], q[126];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[33], q[127]; }
if (c[12]) { x q[172]; }
cx q[30], q[125];
cx q[32], q[31];
ccx q[31], q[126], q[173];
cx q[173], q[125];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[31], q[126]; }
if (c[13]) { x q[173]; }
cx q[32], q[31];
ccx q[32], q[127], q[173];
cx q[173], q[125];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[32], q[127]; }
if (c[13]) { x q[173]; }
cx q[31], q[126];
cx q[32], q[127];
ccx q[34], q[128], q[174];
cx q[174], q[129];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[34], q[128]; }
if (c[14]) { x q[174]; }
cx q[34], q[33];
ccx q[33], q[129], q[172];
cx q[172], q[128];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[33], q[129]; }
if (c[12]) { x q[172]; }
cx q[34], q[33];
ccx q[33], q[128], q[172];
cx q[172], q[129];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[33], q[128]; }
if (c[12]) { x q[172]; }
cx q[33], q[128];
cx q[34], q[129];
rz(0.11250000000000006) q[125];
cx q[128], q[125];
cx q[126], q[125];
rz(-0.11250000000000004) q[125];
cx q[126], q[125];
cx q[128], q[125];
cx q[128], q[125];
cx q[127], q[125];
rz(-0.11249999999999981) q[125];
cx q[127], q[125];
cx q[128], q[125];
cx q[128], q[125];
cx q[127], q[125];
cx q[126], q[125];
rz(-0.11249999999999993) q[125];
cx q[126], q[125];
cx q[127], q[125];
cx q[128], q[125];
cx q[129], q[125];
rz(-0.3375000000000002) q[125];
cx q[129], q[125];
cx q[129], q[125];
cx q[128], q[125];
cx q[126], q[125];
rz(-0.11250000000000002) q[125];
cx q[126], q[125];
cx q[128], q[125];
cx q[129], q[125];
cx q[129], q[125];
cx q[128], q[125];
cx q[127], q[125];
rz(-0.11249999999999999) q[125];
cx q[127], q[125];
cx q[128], q[125];
cx q[129], q[125];
cx q[129], q[125];
cx q[128], q[125];
cx q[127], q[125];
cx q[126], q[125];
rz(-0.1124999999999999) q[125];
cx q[126], q[125];
cx q[127], q[125];
cx q[128], q[125];
cx q[129], q[125];
ccx q[31], q[32], q[173];
cx q[173], q[30];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[31], q[32]; }
if (c[13]) { x q[173]; }
cx q[31], q[30];
cx q[32], q[30];
ccx q[33], q[32], q[173];
cx q[173], q[31];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[33], q[32]; }
if (c[13]) { x q[173]; }
cx q[34], q[33];
ccx q[33], q[31], q[173];
cx q[173], q[32];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[33], q[31]; }
if (c[13]) { x q[173]; }
cx q[34], q[33];
ccx q[34], q[32], q[173];
cx q[173], q[31];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[34], q[32]; }
if (c[13]) { x q[173]; }
swap q[33], q[34];
ccx q[156], q[157], q[175];
cx q[175], q[155];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[156], q[157]; }
if (c[15]) { x q[175]; }
cx q[156], q[155];
cx q[157], q[155];
ccx q[158], q[157], q[175];
cx q[175], q[156];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[158], q[157]; }
if (c[15]) { x q[175]; }
cx q[159], q[158];
ccx q[158], q[156], q[175];
cx q[175], q[157];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[158], q[156]; }
if (c[15]) { x q[175]; }
cx q[159], q[158];
ccx q[159], q[157], q[174];
cx q[174], q[156];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[159], q[157]; }
if (c[14]) { x q[174]; }
swap q[158], q[159];
ccx q[151], q[152], q[175];
cx q[175], q[150];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[151], q[152]; }
if (c[15]) { x q[175]; }
cx q[151], q[150];
cx q[152], q[150];
ccx q[153], q[152], q[174];
cx q[174], q[151];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[153], q[152]; }
if (c[14]) { x q[174]; }
cx q[154], q[153];
ccx q[153], q[151], q[172];
cx q[172], q[152];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[153], q[151]; }
if (c[12]) { x q[172]; }
cx q[154], q[153];
ccx q[154], q[152], q[172];
cx q[172], q[151];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[154], q[152]; }
if (c[12]) { x q[172]; }
swap q[153], q[154];
ccx q[34], q[127], q[162];
cx q[162], q[126];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[34], q[127]; }
if (c[2]) { x q[162]; }
cx q[34], q[33];
ccx q[33], q[126], q[162];
cx q[162], q[127];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[33], q[126]; }
if (c[2]) { x q[162]; }
cx q[34], q[33];
ccx q[33], q[127], q[162];
cx q[162], q[126];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[33], q[127]; }
if (c[2]) { x q[162]; }
cx q[30], q[125];
cx q[32], q[31];
ccx q[31], q[126], q[160];
cx q[160], q[125];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[31], q[126]; }
if (c[0]) { x q[160]; }
cx q[32], q[31];
ccx q[32], q[127], q[160];
cx q[160], q[125];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[32], q[127]; }
if (c[0]) { x q[160]; }
cx q[31], q[126];
cx q[32], q[127];
ccx q[34], q[128], q[163];
cx q[163], q[129];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[34], q[128]; }
if (c[3]) { x q[163]; }
cx q[34], q[33];
ccx q[33], q[129], q[162];
cx q[162], q[128];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[33], q[129]; }
if (c[2]) { x q[162]; }
cx q[34], q[33];
ccx q[33], q[128], q[162];
cx q[162], q[129];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[33], q[128]; }
if (c[2]) { x q[162]; }
cx q[33], q[128];
cx q[34], q[129];
ccx q[159], q[127], q[160];
cx q[160], q[126];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[159], q[127]; }
if (c[0]) { x q[160]; }
cx q[159], q[158];
ccx q[158], q[126], q[160];
cx q[160], q[127];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[158], q[126]; }
if (c[0]) { x q[160]; }
cx q[159], q[158];
ccx q[158], q[127], q[160];
cx q[160], q[126];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[158], q[127]; }
if (c[0]) { x q[160]; }
cx q[155], q[125];
cx q[157], q[156];
ccx q[156], q[126], q[162];
cx q[162], q[125];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[156], q[126]; }
if (c[2]) { x q[162]; }
cx q[157], q[156];
ccx q[157], q[127], q[162];
cx q[162], q[125];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[157], q[127]; }
if (c[2]) { x q[162]; }
cx q[156], q[126];
cx q[157], q[127];
ccx q[159], q[128], q[163];
cx q[163], q[129];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[159], q[128]; }
if (c[3]) { x q[163]; }
cx q[159], q[158];
ccx q[158], q[129], q[160];
cx q[160], q[128];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[158], q[129]; }
if (c[0]) { x q[160]; }
cx q[159], q[158];
ccx q[158], q[128], q[160];
cx q[160], q[129];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[158], q[128]; }
if (c[0]) { x q[160]; }
cx q[158], q[128];
cx q[159], q[129];
ccx q[154], q[127], q[162];
cx q[162], q[126];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[154], q[127]; }
if (c[2]) { x q[162]; }
cx q[154], q[153];
ccx q[153], q[126], q[162];
cx q[162], q[127];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[153], q[126]; }
if (c[2]) { x q[162]; }
cx q[154], q[153];
ccx q[153], q[127], q[162];
cx q[162], q[126];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[153], q[127]; }
if (c[2]) { x q[162]; }
cx q[150], q[125];
cx q[152], q[151];
ccx q[151], q[126], q[160];
cx q[160], q[125];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[151], q[126]; }
if (c[0]) { x q[160]; }
cx q[152], q[151];
ccx q[152], q[127], q[160];
cx q[160], q[125];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[152], q[127]; }
if (c[0]) { x q[160]; }
cx q[151], q[126];
cx q[152], q[127];
ccx q[154], q[128], q[163];
cx q[163], q[129];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[154], q[128]; }
if (c[3]) { x q[163]; }
cx q[154], q[153];
ccx q[153], q[129], q[162];
cx q[162], q[128];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[153], q[129]; }
if (c[2]) { x q[162]; }
cx q[154], q[153];
ccx q[153], q[128], q[162];
cx q[162], q[129];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[153], q[128]; }
if (c[2]) { x q[162]; }
cx q[153], q[128];
cx q[154], q[129];
ccx q[151], q[152], q[160];
cx q[160], q[150];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[151], q[152]; }
if (c[0]) { x q[160]; }
cx q[151], q[150];
cx q[152], q[150];
ccx q[153], q[152], q[160];
cx q[160], q[151];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[153], q[152]; }
if (c[0]) { x q[160]; }
cx q[154], q[153];
ccx q[153], q[151], q[160];
cx q[160], q[152];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[153], q[151]; }
if (c[0]) { x q[160]; }
cx q[154], q[153];
ccx q[154], q[152], q[160];
cx q[160], q[151];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[154], q[152]; }
if (c[0]) { x q[160]; }
swap q[153], q[154];
ccx q[51], q[52], q[167];
cx q[167], q[50];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[51], q[52]; }
if (c[7]) { x q[167]; }
cx q[51], q[50];
cx q[52], q[50];
ccx q[53], q[52], q[167];
cx q[167], q[51];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[53], q[52]; }
if (c[7]) { x q[167]; }
cx q[54], q[53];
ccx q[53], q[51], q[166];
cx q[166], q[52];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[53], q[51]; }
if (c[6]) { x q[166]; }
cx q[54], q[53];
ccx q[54], q[52], q[166];
cx q[166], q[51];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[54], q[52]; }
if (c[6]) { x q[166]; }
swap q[53], q[54];
ccx q[16], q[17], q[168];
cx q[168], q[15];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[16], q[17]; }
if (c[8]) { x q[168]; }
cx q[16], q[15];
cx q[17], q[15];
ccx q[18], q[17], q[168];
cx q[168], q[16];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[18], q[17]; }
if (c[8]) { x q[168]; }
cx q[19], q[18];
ccx q[18], q[16], q[168];
cx q[168], q[17];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[18], q[16]; }
if (c[8]) { x q[168]; }
cx q[19], q[18];
ccx q[19], q[17], q[168];
cx q[168], q[16];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[19], q[17]; }
if (c[8]) { x q[168]; }
swap q[18], q[19];
ccx q[14], q[27], q[166];
cx q[166], q[26];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[14], q[27]; }
if (c[6]) { x q[166]; }
cx q[14], q[13];
ccx q[13], q[26], q[166];
cx q[166], q[27];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[13], q[26]; }
if (c[6]) { x q[166]; }
cx q[14], q[13];
ccx q[13], q[27], q[166];
cx q[166], q[26];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[13], q[27]; }
if (c[6]) { x q[166]; }
cx q[10], q[25];
cx q[12], q[11];
ccx q[11], q[26], q[167];
cx q[167], q[25];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[11], q[26]; }
if (c[7]) { x q[167]; }
cx q[12], q[11];
ccx q[12], q[27], q[167];
cx q[167], q[25];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[12], q[27]; }
if (c[7]) { x q[167]; }
cx q[11], q[26];
cx q[12], q[27];
ccx q[14], q[28], q[168];
cx q[168], q[29];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[14], q[28]; }
if (c[8]) { x q[168]; }
cx q[14], q[13];
ccx q[13], q[29], q[166];
cx q[166], q[28];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[13], q[29]; }
if (c[6]) { x q[166]; }
cx q[14], q[13];
ccx q[13], q[28], q[166];
cx q[166], q[29];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[13], q[28]; }
if (c[6]) { x q[166]; }
cx q[13], q[28];
cx q[14], q[29];
ccx q[19], q[27], q[167];
cx q[167], q[26];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[19], q[27]; }
if (c[7]) { x q[167]; }
cx q[19], q[18];
ccx q[18], q[26], q[167];
cx q[167], q[27];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[18], q[26]; }
if (c[7]) { x q[167]; }
cx q[19], q[18];
ccx q[18], q[27], q[167];
cx q[167], q[26];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[18], q[27]; }
if (c[7]) { x q[167]; }
cx q[15], q[25];
cx q[17], q[16];
ccx q[16], q[26], q[166];
cx q[166], q[25];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[16], q[26]; }
if (c[6]) { x q[166]; }
cx q[17], q[16];
ccx q[17], q[27], q[166];
cx q[166], q[25];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[17], q[27]; }
if (c[6]) { x q[166]; }
cx q[16], q[26];
cx q[17], q[27];
ccx q[19], q[28], q[168];
cx q[168], q[29];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[19], q[28]; }
if (c[8]) { x q[168]; }
cx q[19], q[18];
ccx q[18], q[29], q[167];
cx q[167], q[28];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[18], q[29]; }
if (c[7]) { x q[167]; }
cx q[19], q[18];
ccx q[18], q[28], q[167];
cx q[167], q[29];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[18], q[28]; }
if (c[7]) { x q[167]; }
cx q[18], q[28];
cx q[19], q[29];
ccx q[54], q[27], q[166];
cx q[166], q[26];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[54], q[27]; }
if (c[6]) { x q[166]; }
cx q[54], q[53];
ccx q[53], q[26], q[166];
cx q[166], q[27];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[53], q[26]; }
if (c[6]) { x q[166]; }
cx q[54], q[53];
ccx q[53], q[27], q[166];
cx q[166], q[26];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[53], q[27]; }
if (c[6]) { x q[166]; }
cx q[50], q[25];
cx q[52], q[51];
ccx q[51], q[26], q[167];
cx q[167], q[25];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[51], q[26]; }
if (c[7]) { x q[167]; }
cx q[52], q[51];
ccx q[52], q[27], q[167];
cx q[167], q[25];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[52], q[27]; }
if (c[7]) { x q[167]; }
cx q[51], q[26];
cx q[52], q[27];
ccx q[54], q[28], q[168];
cx q[168], q[29];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[54], q[28]; }
if (c[8]) { x q[168]; }
cx q[54], q[53];
ccx q[53], q[29], q[166];
cx q[166], q[28];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[53], q[29]; }
if (c[6]) { x q[166]; }
cx q[54], q[53];
ccx q[53], q[28], q[166];
cx q[166], q[29];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[53], q[28]; }
if (c[6]) { x q[166]; }
cx q[53], q[28];
cx q[54], q[29];
rz(0.11250000000000006) q[25];
cx q[28], q[25];
cx q[26], q[25];
rz(-0.11250000000000004) q[25];
cx q[26], q[25];
cx q[28], q[25];
cx q[28], q[25];
cx q[27], q[25];
rz(-0.11249999999999981) q[25];
cx q[27], q[25];
cx q[28], q[25];
cx q[28], q[25];
cx q[27], q[25];
cx q[26], q[25];
rz(-0.11249999999999993) q[25];
cx q[26], q[25];
cx q[27], q[25];
cx q[28], q[25];
cx q[29], q[25];
rz(-0.3375000000000002) q[25];
cx q[29], q[25];
cx q[29], q[25];
cx q[28], q[25];
cx q[26], q[25];
rz(-0.11250000000000002) q[25];
cx q[26], q[25];
cx q[28], q[25];
cx q[29], q[25];
cx q[29], q[25];
cx q[28], q[25];
cx q[27], q[25];
rz(-0.11249999999999999) q[25];
cx q[27], q[25];
cx q[28], q[25];
cx q[29], q[25];
cx q[29], q[25];
cx q[28], q[25];
cx q[27], q[25];
cx q[26], q[25];
rz(-0.1124999999999999) q[25];
cx q[26], q[25];
cx q[27], q[25];
cx q[28], q[25];
cx q[29], q[25];
ccx q[51], q[52], q[167];
cx q[167], q[50];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[51], q[52]; }
if (c[7]) { x q[167]; }
cx q[51], q[50];
cx q[52], q[50];
ccx q[53], q[52], q[167];
cx q[167], q[51];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[53], q[52]; }
if (c[7]) { x q[167]; }
cx q[54], q[53];
ccx q[53], q[51], q[167];
cx q[167], q[52];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[53], q[51]; }
if (c[7]) { x q[167]; }
cx q[54], q[53];
ccx q[54], q[52], q[167];
cx q[167], q[51];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[54], q[52]; }
if (c[7]) { x q[167]; }
swap q[53], q[54];
ccx q[16], q[17], q[161];
cx q[161], q[15];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[16], q[17]; }
if (c[1]) { x q[161]; }
cx q[16], q[15];
cx q[17], q[15];
ccx q[18], q[17], q[161];
cx q[161], q[16];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[18], q[17]; }
if (c[1]) { x q[161]; }
cx q[19], q[18];
ccx q[18], q[16], q[161];
cx q[161], q[17];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[18], q[16]; }
if (c[1]) { x q[161]; }
cx q[19], q[18];
ccx q[19], q[17], q[161];
cx q[161], q[16];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[19], q[17]; }
if (c[1]) { x q[161]; }
swap q[18], q[19];
ccx q[11], q[12], q[164];
cx q[164], q[10];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[11], q[12]; }
if (c[4]) { x q[164]; }
cx q[11], q[10];
cx q[12], q[10];
ccx q[13], q[12], q[164];
cx q[164], q[11];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[13], q[12]; }
if (c[4]) { x q[164]; }
cx q[14], q[13];
ccx q[13], q[11], q[164];
cx q[164], q[12];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[13], q[11]; }
if (c[4]) { x q[164]; }
cx q[14], q[13];
ccx q[14], q[12], q[164];
cx q[164], q[11];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[14], q[12]; }
if (c[4]) { x q[164]; }
swap q[13], q[14];
ccx q[54], q[27], q[160];
cx q[160], q[26];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[54], q[27]; }
if (c[0]) { x q[160]; }
cx q[54], q[53];
ccx q[53], q[26], q[160];
cx q[160], q[27];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[53], q[26]; }
if (c[0]) { x q[160]; }
cx q[54], q[53];
ccx q[53], q[27], q[160];
cx q[160], q[26];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[53], q[27]; }
if (c[0]) { x q[160]; }
cx q[50], q[25];
cx q[52], q[51];
ccx q[51], q[26], q[162];
cx q[162], q[25];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[51], q[26]; }
if (c[2]) { x q[162]; }
cx q[52], q[51];
ccx q[52], q[27], q[162];
cx q[162], q[25];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[52], q[27]; }
if (c[2]) { x q[162]; }
cx q[51], q[26];
cx q[52], q[27];
ccx q[54], q[28], q[163];
cx q[163], q[29];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[54], q[28]; }
if (c[3]) { x q[163]; }
cx q[54], q[53];
ccx q[53], q[29], q[160];
cx q[160], q[28];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[53], q[29]; }
if (c[0]) { x q[160]; }
cx q[54], q[53];
ccx q[53], q[28], q[160];
cx q[160], q[29];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[53], q[28]; }
if (c[0]) { x q[160]; }
cx q[53], q[28];
cx q[54], q[29];
ccx q[19], q[27], q[162];
cx q[162], q[26];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[19], q[27]; }
if (c[2]) { x q[162]; }
cx q[19], q[18];
ccx q[18], q[26], q[162];
cx q[162], q[27];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[18], q[26]; }
if (c[2]) { x q[162]; }
cx q[19], q[18];
ccx q[18], q[27], q[162];
cx q[162], q[26];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[18], q[27]; }
if (c[2]) { x q[162]; }
cx q[15], q[25];
cx q[17], q[16];
ccx q[16], q[26], q[160];
cx q[160], q[25];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[16], q[26]; }
if (c[0]) { x q[160]; }
cx q[17], q[16];
ccx q[17], q[27], q[160];
cx q[160], q[25];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[17], q[27]; }
if (c[0]) { x q[160]; }
cx q[16], q[26];
cx q[17], q[27];
ccx q[19], q[28], q[163];
cx q[163], q[29];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[19], q[28]; }
if (c[3]) { x q[163]; }
cx q[19], q[18];
ccx q[18], q[29], q[162];
cx q[162], q[28];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[18], q[29]; }
if (c[2]) { x q[162]; }
cx q[19], q[18];
ccx q[18], q[28], q[162];
cx q[162], q[29];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[18], q[28]; }
if (c[2]) { x q[162]; }
cx q[18], q[28];
cx q[19], q[29];
ccx q[14], q[27], q[160];
cx q[160], q[26];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[14], q[27]; }
if (c[0]) { x q[160]; }
cx q[14], q[13];
ccx q[13], q[26], q[160];
cx q[160], q[27];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[13], q[26]; }
if (c[0]) { x q[160]; }
cx q[14], q[13];
ccx q[13], q[27], q[160];
cx q[160], q[26];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[13], q[27]; }
if (c[0]) { x q[160]; }
cx q[10], q[25];
cx q[12], q[11];
ccx q[11], q[26], q[162];
cx q[162], q[25];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[11], q[26]; }
if (c[2]) { x q[162]; }
cx q[12], q[11];
ccx q[12], q[27], q[162];
cx q[162], q[25];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[12], q[27]; }
if (c[2]) { x q[162]; }
cx q[11], q[26];
cx q[12], q[27];
ccx q[14], q[28], q[163];
cx q[163], q[29];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[14], q[28]; }
if (c[3]) { x q[163]; }
cx q[14], q[13];
ccx q[13], q[29], q[160];
cx q[160], q[28];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[13], q[29]; }
if (c[0]) { x q[160]; }
cx q[14], q[13];
ccx q[13], q[28], q[160];
cx q[160], q[29];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[13], q[28]; }
if (c[0]) { x q[160]; }
cx q[13], q[28];
cx q[14], q[29];
ccx q[11], q[12], q[162];
cx q[162], q[10];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[11], q[12]; }
if (c[2]) { x q[162]; }
cx q[11], q[10];
cx q[12], q[10];
ccx q[13], q[12], q[162];
cx q[162], q[11];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[13], q[12]; }
if (c[2]) { x q[162]; }
cx q[14], q[13];
ccx q[13], q[11], q[162];
cx q[162], q[12];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[13], q[11]; }
if (c[2]) { x q[162]; }
cx q[14], q[13];
ccx q[14], q[12], q[162];
cx q[162], q[11];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[14], q[12]; }
if (c[2]) { x q[162]; }
swap q[13], q[14];
ccx q[71], q[72], q[165];
cx q[165], q[70];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[71], q[72]; }
if (c[5]) { x q[165]; }
cx q[71], q[70];
cx q[72], q[70];
ccx q[73], q[72], q[165];
cx q[165], q[71];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[73], q[72]; }
if (c[5]) { x q[165]; }
cx q[74], q[73];
ccx q[73], q[71], q[165];
cx q[165], q[72];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[73], q[71]; }
if (c[5]) { x q[165]; }
cx q[74], q[73];
ccx q[74], q[72], q[165];
cx q[165], q[71];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[74], q[72]; }
if (c[5]) { x q[165]; }
swap q[73], q[74];
ccx q[36], q[37], q[170];
cx q[170], q[35];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[36], q[37]; }
if (c[10]) { x q[170]; }
cx q[36], q[35];
cx q[37], q[35];
ccx q[38], q[37], q[170];
cx q[170], q[36];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[38], q[37]; }
if (c[10]) { x q[170]; }
cx q[39], q[38];
ccx q[38], q[36], q[170];
cx q[170], q[37];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[38], q[36]; }
if (c[10]) { x q[170]; }
cx q[39], q[38];
ccx q[39], q[37], q[170];
cx q[170], q[36];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[39], q[37]; }
if (c[10]) { x q[170]; }
swap q[38], q[39];
ccx q[34], q[7], q[166];
cx q[166], q[6];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[34], q[7]; }
if (c[6]) { x q[166]; }
cx q[34], q[33];
ccx q[33], q[6], q[166];
cx q[166], q[7];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[33], q[6]; }
if (c[6]) { x q[166]; }
cx q[34], q[33];
ccx q[33], q[7], q[166];
cx q[166], q[6];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[33], q[7]; }
if (c[6]) { x q[166]; }
cx q[30], q[5];
cx q[32], q[31];
ccx q[31], q[6], q[167];
cx q[167], q[5];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[31], q[6]; }
if (c[7]) { x q[167]; }
cx q[32], q[31];
ccx q[32], q[7], q[167];
cx q[167], q[5];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[32], q[7]; }
if (c[7]) { x q[167]; }
cx q[31], q[6];
cx q[32], q[7];
ccx q[34], q[8], q[161];
cx q[161], q[9];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[34], q[8]; }
if (c[1]) { x q[161]; }
cx q[34], q[33];
ccx q[33], q[9], q[161];
cx q[161], q[8];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[33], q[9]; }
if (c[1]) { x q[161]; }
cx q[34], q[33];
ccx q[33], q[8], q[161];
cx q[161], q[9];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[33], q[8]; }
if (c[1]) { x q[161]; }
cx q[33], q[8];
cx q[34], q[9];
ccx q[39], q[7], q[167];
cx q[167], q[6];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[39], q[7]; }
if (c[7]) { x q[167]; }
cx q[39], q[38];
ccx q[38], q[6], q[167];
cx q[167], q[7];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[38], q[6]; }
if (c[7]) { x q[167]; }
cx q[39], q[38];
ccx q[38], q[7], q[167];
cx q[167], q[6];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[38], q[7]; }
if (c[7]) { x q[167]; }
cx q[35], q[5];
cx q[37], q[36];
ccx q[36], q[6], q[161];
cx q[161], q[5];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[36], q[6]; }
if (c[1]) { x q[161]; }
cx q[37], q[36];
ccx q[37], q[7], q[161];
cx q[161], q[5];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[37], q[7]; }
if (c[1]) { x q[161]; }
cx q[36], q[6];
cx q[37], q[7];
ccx q[39], q[8], q[166];
cx q[166], q[9];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[39], q[8]; }
if (c[6]) { x q[166]; }
cx q[39], q[38];
ccx q[38], q[9], q[166];
cx q[166], q[8];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[38], q[9]; }
if (c[6]) { x q[166]; }
cx q[39], q[38];
ccx q[38], q[8], q[166];
cx q[166], q[9];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[38], q[8]; }
if (c[6]) { x q[166]; }
cx q[38], q[8];
cx q[39], q[9];
ccx q[74], q[7], q[161];
cx q[161], q[6];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[74], q[7]; }
if (c[1]) { x q[161]; }
cx q[74], q[73];
ccx q[73], q[6], q[161];
cx q[161], q[7];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[73], q[6]; }
if (c[1]) { x q[161]; }
cx q[74], q[73];
ccx q[73], q[7], q[161];
cx q[161], q[6];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[73], q[7]; }
if (c[1]) { x q[161]; }
cx q[70], q[5];
cx q[72], q[71];
ccx q[71], q[6], q[166];
cx q[166], q[5];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[71], q[6]; }
if (c[6]) { x q[166]; }
cx q[72], q[71];
ccx q[72], q[7], q[166];
cx q[166], q[5];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[72], q[7]; }
if (c[6]) { x q[166]; }
cx q[71], q[6];
cx q[72], q[7];
ccx q[74], q[8], q[167];
cx q[167], q[9];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[74], q[8]; }
if (c[7]) { x q[167]; }
cx q[74], q[73];
ccx q[73], q[9], q[161];
cx q[161], q[8];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[73], q[9]; }
if (c[1]) { x q[161]; }
cx q[74], q[73];
ccx q[73], q[8], q[161];
cx q[161], q[9];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[73], q[8]; }
if (c[1]) { x q[161]; }
cx q[73], q[8];
cx q[74], q[9];
rz(0.11250000000000006) q[5];
cx q[8], q[5];
cx q[6], q[5];
rz(-0.11250000000000004) q[5];
cx q[6], q[5];
cx q[8], q[5];
cx q[8], q[5];
cx q[7], q[5];
rz(-0.11249999999999981) q[5];
cx q[7], q[5];
cx q[8], q[5];
cx q[8], q[5];
cx q[7], q[5];
cx q[6], q[5];
rz(-0.11249999999999993) q[5];
cx q[6], q[5];
cx q[7], q[5];
cx q[8], q[5];
cx q[9], q[5];
rz(-0.3375000000000002) q[5];
cx q[9], q[5];
cx q[9], q[5];
cx q[8], q[5];
cx q[6], q[5];
rz(-0.11250000000000002) q[5];
cx q[6], q[5];
cx q[8], q[5];
cx q[9], q[5];
cx q[9], q[5];
cx q[8], q[5];
cx q[7], q[5];
rz(-0.11249999999999999) q[5];
cx q[7], q[5];
cx q[8], q[5];
cx q[9], q[5];
cx q[9], q[5];
cx q[8], q[5];
cx q[7], q[5];
cx q[6], q[5];
rz(-0.1124999999999999) q[5];
cx q[6], q[5];
cx q[7], q[5];
cx q[8], q[5];
cx q[9], q[5];
ccx q[71], q[72], q[166];
cx q[166], q[70];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[71], q[72]; }
if (c[6]) { x q[166]; }
cx q[71], q[70];
cx q[72], q[70];
ccx q[73], q[72], q[166];
cx q[166], q[71];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[73], q[72]; }
if (c[6]) { x q[166]; }
cx q[74], q[73];
ccx q[73], q[71], q[166];
cx q[166], q[72];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[73], q[71]; }
if (c[6]) { x q[166]; }
cx q[74], q[73];
ccx q[74], q[72], q[166];
cx q[166], q[71];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[74], q[72]; }
if (c[6]) { x q[166]; }
swap q[73], q[74];
ccx q[36], q[37], q[168];
cx q[168], q[35];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[36], q[37]; }
if (c[8]) { x q[168]; }
cx q[36], q[35];
cx q[37], q[35];
ccx q[38], q[37], q[168];
cx q[168], q[36];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[38], q[37]; }
if (c[8]) { x q[168]; }
cx q[39], q[38];
ccx q[38], q[36], q[168];
cx q[168], q[37];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[38], q[36]; }
if (c[8]) { x q[168]; }
cx q[39], q[38];
ccx q[39], q[37], q[167];
cx q[167], q[36];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[39], q[37]; }
if (c[7]) { x q[167]; }
swap q[38], q[39];
ccx q[31], q[32], q[164];
cx q[164], q[30];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[31], q[32]; }
if (c[4]) { x q[164]; }
cx q[31], q[30];
cx q[32], q[30];
ccx q[33], q[32], q[164];
cx q[164], q[31];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[33], q[32]; }
if (c[4]) { x q[164]; }
cx q[34], q[33];
ccx q[33], q[31], q[164];
cx q[164], q[32];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[33], q[31]; }
if (c[4]) { x q[164]; }
cx q[34], q[33];
ccx q[34], q[32], q[164];
cx q[164], q[31];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[34], q[32]; }
if (c[4]) { x q[164]; }
swap q[33], q[34];
ccx q[74], q[7], q[160];
cx q[160], q[6];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[74], q[7]; }
if (c[0]) { x q[160]; }
cx q[74], q[73];
ccx q[73], q[6], q[160];
cx q[160], q[7];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[73], q[6]; }
if (c[0]) { x q[160]; }
cx q[74], q[73];
ccx q[73], q[7], q[160];
cx q[160], q[6];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[73], q[7]; }
if (c[0]) { x q[160]; }
cx q[70], q[5];
cx q[72], q[71];
ccx q[71], q[6], q[162];
cx q[162], q[5];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[71], q[6]; }
if (c[2]) { x q[162]; }
cx q[72], q[71];
ccx q[72], q[7], q[162];
cx q[162], q[5];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[72], q[7]; }
if (c[2]) { x q[162]; }
cx q[71], q[6];
cx q[72], q[7];
ccx q[74], q[8], q[163];
cx q[163], q[9];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[74], q[8]; }
if (c[3]) { x q[163]; }
cx q[74], q[73];
ccx q[73], q[9], q[160];
cx q[160], q[8];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[73], q[9]; }
if (c[0]) { x q[160]; }
cx q[74], q[73];
ccx q[73], q[8], q[160];
cx q[160], q[9];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[73], q[8]; }
if (c[0]) { x q[160]; }
cx q[73], q[8];
cx q[74], q[9];
ccx q[39], q[7], q[162];
cx q[162], q[6];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[39], q[7]; }
if (c[2]) { x q[162]; }
cx q[39], q[38];
ccx q[38], q[6], q[162];
cx q[162], q[7];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[38], q[6]; }
if (c[2]) { x q[162]; }
cx q[39], q[38];
ccx q[38], q[7], q[162];
cx q[162], q[6];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[38], q[7]; }
if (c[2]) { x q[162]; }
cx q[35], q[5];
cx q[37], q[36];
ccx q[36], q[6], q[160];
cx q[160], q[5];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[36], q[6]; }
if (c[0]) { x q[160]; }
cx q[37], q[36];
ccx q[37], q[7], q[160];
cx q[160], q[5];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[37], q[7]; }
if (c[0]) { x q[160]; }
cx q[36], q[6];
cx q[37], q[7];
ccx q[39], q[8], q[163];
cx q[163], q[9];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[39], q[8]; }
if (c[3]) { x q[163]; }
cx q[39], q[38];
ccx q[38], q[9], q[162];
cx q[162], q[8];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[38], q[9]; }
if (c[2]) { x q[162]; }
cx q[39], q[38];
ccx q[38], q[8], q[162];
cx q[162], q[9];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[38], q[8]; }
if (c[2]) { x q[162]; }
cx q[38], q[8];
cx q[39], q[9];
ccx q[34], q[7], q[160];
cx q[160], q[6];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[34], q[7]; }
if (c[0]) { x q[160]; }
cx q[34], q[33];
ccx q[33], q[6], q[160];
cx q[160], q[7];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[33], q[6]; }
if (c[0]) { x q[160]; }
cx q[34], q[33];
ccx q[33], q[7], q[160];
cx q[160], q[6];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[33], q[7]; }
if (c[0]) { x q[160]; }
cx q[30], q[5];
cx q[32], q[31];
ccx q[31], q[6], q[162];
cx q[162], q[5];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[31], q[6]; }
if (c[2]) { x q[162]; }
cx q[32], q[31];
ccx q[32], q[7], q[162];
cx q[162], q[5];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[32], q[7]; }
if (c[2]) { x q[162]; }
cx q[31], q[6];
cx q[32], q[7];
ccx q[34], q[8], q[163];
cx q[163], q[9];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[34], q[8]; }
if (c[3]) { x q[163]; }
cx q[34], q[33];
ccx q[33], q[9], q[160];
cx q[160], q[8];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[33], q[9]; }
if (c[0]) { x q[160]; }
cx q[34], q[33];
ccx q[33], q[8], q[160];
cx q[160], q[9];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[33], q[8]; }
if (c[0]) { x q[160]; }
cx q[33], q[8];
cx q[34], q[9];
ccx q[31], q[32], q[162];
cx q[162], q[30];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[31], q[32]; }
if (c[2]) { x q[162]; }
cx q[31], q[30];
cx q[32], q[30];
ccx q[33], q[32], q[162];
cx q[162], q[31];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[33], q[32]; }
if (c[2]) { x q[162]; }
cx q[34], q[33];
ccx q[33], q[31], q[162];
cx q[162], q[32];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[33], q[31]; }
if (c[2]) { x q[162]; }
cx q[34], q[33];
ccx q[34], q[32], q[162];
cx q[162], q[31];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[34], q[32]; }
if (c[2]) { x q[162]; }
swap q[33], q[34];
ccx q[81], q[82], q[165];
cx q[165], q[80];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[81], q[82]; }
if (c[5]) { x q[165]; }
cx q[81], q[80];
cx q[82], q[80];
ccx q[83], q[82], q[165];
cx q[165], q[81];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[83], q[82]; }
if (c[5]) { x q[165]; }
cx q[84], q[83];
ccx q[83], q[81], q[165];
cx q[165], q[82];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[83], q[81]; }
if (c[5]) { x q[165]; }
cx q[84], q[83];
ccx q[84], q[82], q[165];
cx q[165], q[81];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[84], q[82]; }
if (c[5]) { x q[165]; }
swap q[83], q[84];
ccx q[46], q[47], q[169];
cx q[169], q[45];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[46], q[47]; }
if (c[9]) { x q[169]; }
cx q[46], q[45];
cx q[47], q[45];
ccx q[48], q[47], q[169];
cx q[169], q[46];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[48], q[47]; }
if (c[9]) { x q[169]; }
cx q[49], q[48];
ccx q[48], q[46], q[169];
cx q[169], q[47];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[48], q[46]; }
if (c[9]) { x q[169]; }
cx q[49], q[48];
ccx q[49], q[47], q[169];
cx q[169], q[46];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[49], q[47]; }
if (c[9]) { x q[169]; }
swap q[48], q[49];
ccx q[44], q[57], q[173];
cx q[173], q[56];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[44], q[57]; }
if (c[13]) { x q[173]; }
cx q[44], q[43];
ccx q[43], q[56], q[173];
cx q[173], q[57];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[43], q[56]; }
if (c[13]) { x q[173]; }
cx q[44], q[43];
ccx q[43], q[57], q[173];
cx q[173], q[56];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[43], q[57]; }
if (c[13]) { x q[173]; }
cx q[40], q[55];
cx q[42], q[41];
ccx q[41], q[56], q[171];
cx q[171], q[55];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[41], q[56]; }
if (c[11]) { x q[171]; }
cx q[42], q[41];
ccx q[42], q[57], q[171];
cx q[171], q[55];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[42], q[57]; }
if (c[11]) { x q[171]; }
cx q[41], q[56];
cx q[42], q[57];
ccx q[44], q[58], q[172];
cx q[172], q[59];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[44], q[58]; }
if (c[12]) { x q[172]; }
cx q[44], q[43];
ccx q[43], q[59], q[172];
cx q[172], q[58];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[43], q[59]; }
if (c[12]) { x q[172]; }
cx q[44], q[43];
ccx q[43], q[58], q[172];
cx q[172], q[59];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[43], q[58]; }
if (c[12]) { x q[172]; }
cx q[43], q[58];
cx q[44], q[59];
ccx q[49], q[57], q[169];
cx q[169], q[56];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[49], q[57]; }
if (c[9]) { x q[169]; }
cx q[49], q[48];
ccx q[48], q[56], q[169];
cx q[169], q[57];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[48], q[56]; }
if (c[9]) { x q[169]; }
cx q[49], q[48];
ccx q[48], q[57], q[169];
cx q[169], q[56];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[48], q[57]; }
if (c[9]) { x q[169]; }
cx q[45], q[55];
cx q[47], q[46];
ccx q[46], q[56], q[170];
cx q[170], q[55];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[46], q[56]; }
if (c[10]) { x q[170]; }
cx q[47], q[46];
ccx q[47], q[57], q[170];
cx q[170], q[55];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[47], q[57]; }
if (c[10]) { x q[170]; }
cx q[46], q[56];
cx q[47], q[57];
ccx q[49], q[58], q[172];
cx q[172], q[59];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[49], q[58]; }
if (c[12]) { x q[172]; }
cx q[49], q[48];
ccx q[48], q[59], q[169];
cx q[169], q[58];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[48], q[59]; }
if (c[9]) { x q[169]; }
cx q[49], q[48];
ccx q[48], q[58], q[169];
cx q[169], q[59];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[48], q[58]; }
if (c[9]) { x q[169]; }
cx q[48], q[58];
cx q[49], q[59];
ccx q[84], q[57], q[165];
cx q[165], q[56];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[84], q[57]; }
if (c[5]) { x q[165]; }
cx q[84], q[83];
ccx q[83], q[56], q[165];
cx q[165], q[57];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[83], q[56]; }
if (c[5]) { x q[165]; }
cx q[84], q[83];
ccx q[83], q[57], q[165];
cx q[165], q[56];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[83], q[57]; }
if (c[5]) { x q[165]; }
cx q[80], q[55];
cx q[82], q[81];
ccx q[81], q[56], q[169];
cx q[169], q[55];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[81], q[56]; }
if (c[9]) { x q[169]; }
cx q[82], q[81];
ccx q[82], q[57], q[169];
cx q[169], q[55];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[82], q[57]; }
if (c[9]) { x q[169]; }
cx q[81], q[56];
cx q[82], q[57];
ccx q[84], q[58], q[170];
cx q[170], q[59];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[84], q[58]; }
if (c[10]) { x q[170]; }
cx q[84], q[83];
ccx q[83], q[59], q[165];
cx q[165], q[58];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[83], q[59]; }
if (c[5]) { x q[165]; }
cx q[84], q[83];
ccx q[83], q[58], q[165];
cx q[165], q[59];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[83], q[58]; }
if (c[5]) { x q[165]; }
cx q[83], q[58];
cx q[84], q[59];
rz(0.11250000000000006) q[55];
cx q[58], q[55];
cx q[56], q[55];
rz(-0.11250000000000004) q[55];
cx q[56], q[55];
cx q[58], q[55];
cx q[58], q[55];
cx q[57], q[55];
rz(-0.11249999999999981) q[55];
cx q[57], q[55];
cx q[58], q[55];
cx q[58], q[55];
cx q[57], q[55];
cx q[56], q[55];
rz(-0.11249999999999993) q[55];
cx q[56], q[55];
cx q[57], q[55];
cx q[58], q[55];
cx q[59], q[55];
rz(-0.3375000000000002) q[55];
cx q[59], q[55];
cx q[59], q[55];
cx q[58], q[55];
cx q[56], q[55];
rz(-0.11250000000000002) q[55];
cx q[56], q[55];
cx q[58], q[55];
cx q[59], q[55];
cx q[59], q[55];
cx q[58], q[55];
cx q[57], q[55];
rz(-0.11249999999999999) q[55];
cx q[57], q[55];
cx q[58], q[55];
cx q[59], q[55];
cx q[59], q[55];
cx q[58], q[55];
cx q[57], q[55];
cx q[56], q[55];
rz(-0.1124999999999999) q[55];
cx q[56], q[55];
cx q[57], q[55];
cx q[58], q[55];
cx q[59], q[55];
ccx q[81], q[82], q[169];
cx q[169], q[80];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[81], q[82]; }
if (c[9]) { x q[169]; }
cx q[81], q[80];
cx q[82], q[80];
ccx q[83], q[82], q[169];
cx q[169], q[81];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[83], q[82]; }
if (c[9]) { x q[169]; }
cx q[84], q[83];
ccx q[83], q[81], q[169];
cx q[169], q[82];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[83], q[81]; }
if (c[9]) { x q[169]; }
cx q[84], q[83];
ccx q[84], q[82], q[169];
cx q[169], q[81];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[84], q[82]; }
if (c[9]) { x q[169]; }
swap q[83], q[84];
ccx q[46], q[47], q[172];
cx q[172], q[45];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[46], q[47]; }
if (c[12]) { x q[172]; }
cx q[46], q[45];
cx q[47], q[45];
ccx q[48], q[47], q[172];
cx q[172], q[46];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[48], q[47]; }
if (c[12]) { x q[172]; }
cx q[49], q[48];
ccx q[48], q[46], q[172];
cx q[172], q[47];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[48], q[46]; }
if (c[12]) { x q[172]; }
cx q[49], q[48];
ccx q[49], q[47], q[172];
cx q[172], q[46];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[49], q[47]; }
if (c[12]) { x q[172]; }
swap q[48], q[49];
ccx q[41], q[42], q[171];
cx q[171], q[40];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[41], q[42]; }
if (c[11]) { x q[171]; }
cx q[41], q[40];
cx q[42], q[40];
ccx q[43], q[42], q[171];
cx q[171], q[41];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[43], q[42]; }
if (c[11]) { x q[171]; }
cx q[44], q[43];
ccx q[43], q[41], q[171];
cx q[171], q[42];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[43], q[41]; }
if (c[11]) { x q[171]; }
cx q[44], q[43];
ccx q[44], q[42], q[171];
cx q[171], q[41];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[44], q[42]; }
if (c[11]) { x q[171]; }
swap q[43], q[44];
ccx q[84], q[57], q[166];
cx q[166], q[56];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[84], q[57]; }
if (c[6]) { x q[166]; }
cx q[84], q[83];
ccx q[83], q[56], q[166];
cx q[166], q[57];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[83], q[56]; }
if (c[6]) { x q[166]; }
cx q[84], q[83];
ccx q[83], q[57], q[166];
cx q[166], q[56];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[83], q[57]; }
if (c[6]) { x q[166]; }
cx q[80], q[55];
cx q[82], q[81];
ccx q[81], q[56], q[161];
cx q[161], q[55];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[81], q[56]; }
if (c[1]) { x q[161]; }
cx q[82], q[81];
ccx q[82], q[57], q[161];
cx q[161], q[55];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[82], q[57]; }
if (c[1]) { x q[161]; }
cx q[81], q[56];
cx q[82], q[57];
ccx q[84], q[58], q[167];
cx q[167], q[59];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[84], q[58]; }
if (c[7]) { x q[167]; }
cx q[84], q[83];
ccx q[83], q[59], q[166];
cx q[166], q[58];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[83], q[59]; }
if (c[6]) { x q[166]; }
cx q[84], q[83];
ccx q[83], q[58], q[166];
cx q[166], q[59];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[83], q[58]; }
if (c[6]) { x q[166]; }
cx q[83], q[58];
cx q[84], q[59];
ccx q[49], q[57], q[161];
cx q[161], q[56];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[49], q[57]; }
if (c[1]) { x q[161]; }
cx q[49], q[48];
ccx q[48], q[56], q[161];
cx q[161], q[57];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[48], q[56]; }
if (c[1]) { x q[161]; }
cx q[49], q[48];
ccx q[48], q[57], q[161];
cx q[161], q[56];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[48], q[57]; }
if (c[1]) { x q[161]; }
cx q[45], q[55];
cx q[47], q[46];
ccx q[46], q[56], q[166];
cx q[166], q[55];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[46], q[56]; }
if (c[6]) { x q[166]; }
cx q[47], q[46];
ccx q[47], q[57], q[166];
cx q[166], q[55];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[47], q[57]; }
if (c[6]) { x q[166]; }
cx q[46], q[56];
cx q[47], q[57];
ccx q[49], q[58], q[167];
cx q[167], q[59];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[49], q[58]; }
if (c[7]) { x q[167]; }
cx q[49], q[48];
ccx q[48], q[59], q[161];
cx q[161], q[58];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[48], q[59]; }
if (c[1]) { x q[161]; }
cx q[49], q[48];
ccx q[48], q[58], q[161];
cx q[161], q[59];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[48], q[58]; }
if (c[1]) { x q[161]; }
cx q[48], q[58];
cx q[49], q[59];
ccx q[44], q[57], q[166];
cx q[166], q[56];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[44], q[57]; }
if (c[6]) { x q[166]; }
cx q[44], q[43];
ccx q[43], q[56], q[166];
cx q[166], q[57];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[43], q[56]; }
if (c[6]) { x q[166]; }
cx q[44], q[43];
ccx q[43], q[57], q[166];
cx q[166], q[56];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[43], q[57]; }
if (c[6]) { x q[166]; }
cx q[40], q[55];
cx q[42], q[41];
ccx q[41], q[56], q[161];
cx q[161], q[55];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[41], q[56]; }
if (c[1]) { x q[161]; }
cx q[42], q[41];
ccx q[42], q[57], q[161];
cx q[161], q[55];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[42], q[57]; }
if (c[1]) { x q[161]; }
cx q[41], q[56];
cx q[42], q[57];
ccx q[44], q[58], q[167];
cx q[167], q[59];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[44], q[58]; }
if (c[7]) { x q[167]; }
cx q[44], q[43];
ccx q[43], q[59], q[166];
cx q[166], q[58];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[43], q[59]; }
if (c[6]) { x q[166]; }
cx q[44], q[43];
ccx q[43], q[58], q[166];
cx q[166], q[59];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[43], q[58]; }
if (c[6]) { x q[166]; }
cx q[43], q[58];
cx q[44], q[59];
ccx q[41], q[42], q[161];
cx q[161], q[40];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[41], q[42]; }
if (c[1]) { x q[161]; }
cx q[41], q[40];
cx q[42], q[40];
ccx q[43], q[42], q[161];
cx q[161], q[41];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[43], q[42]; }
if (c[1]) { x q[161]; }
cx q[44], q[43];
ccx q[43], q[41], q[161];
cx q[161], q[42];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[43], q[41]; }
if (c[1]) { x q[161]; }
cx q[44], q[43];
ccx q[44], q[42], q[161];
cx q[161], q[41];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[44], q[42]; }
if (c[1]) { x q[161]; }
swap q[43], q[44];
ccx q[101], q[102], q[169];
cx q[169], q[100];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[101], q[102]; }
if (c[9]) { x q[169]; }
cx q[101], q[100];
cx q[102], q[100];
ccx q[103], q[102], q[169];
cx q[169], q[101];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[103], q[102]; }
if (c[9]) { x q[169]; }
cx q[104], q[103];
ccx q[103], q[101], q[169];
cx q[169], q[102];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[103], q[101]; }
if (c[9]) { x q[169]; }
cx q[104], q[103];
ccx q[104], q[102], q[169];
cx q[169], q[101];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[104], q[102]; }
if (c[9]) { x q[169]; }
swap q[103], q[104];
ccx q[66], q[67], q[173];
cx q[173], q[65];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[66], q[67]; }
if (c[13]) { x q[173]; }
cx q[66], q[65];
cx q[67], q[65];
ccx q[68], q[67], q[173];
cx q[173], q[66];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[68], q[67]; }
if (c[13]) { x q[173]; }
cx q[69], q[68];
ccx q[68], q[66], q[173];
cx q[173], q[67];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[68], q[66]; }
if (c[13]) { x q[173]; }
cx q[69], q[68];
ccx q[69], q[67], q[173];
cx q[173], q[66];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[69], q[67]; }
if (c[13]) { x q[173]; }
swap q[68], q[69];
ccx q[64], q[77], q[174];
cx q[174], q[76];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[64], q[77]; }
if (c[14]) { x q[174]; }
cx q[64], q[63];
ccx q[63], q[76], q[174];
cx q[174], q[77];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[63], q[76]; }
if (c[14]) { x q[174]; }
cx q[64], q[63];
ccx q[63], q[77], q[174];
cx q[174], q[76];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[63], q[77]; }
if (c[14]) { x q[174]; }
cx q[60], q[75];
cx q[62], q[61];
ccx q[61], q[76], q[175];
cx q[175], q[75];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[61], q[76]; }
if (c[15]) { x q[175]; }
cx q[62], q[61];
ccx q[62], q[77], q[175];
cx q[175], q[75];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[62], q[77]; }
if (c[15]) { x q[175]; }
cx q[61], q[76];
cx q[62], q[77];
ccx q[64], q[78], q[174];
cx q[174], q[79];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[64], q[78]; }
if (c[14]) { x q[174]; }
cx q[64], q[63];
ccx q[63], q[79], q[174];
cx q[174], q[78];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[63], q[79]; }
if (c[14]) { x q[174]; }
cx q[64], q[63];
ccx q[63], q[78], q[174];
cx q[174], q[79];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[63], q[78]; }
if (c[14]) { x q[174]; }
cx q[63], q[78];
cx q[64], q[79];
ccx q[69], q[77], q[171];
cx q[171], q[76];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[69], q[77]; }
if (c[11]) { x q[171]; }
cx q[69], q[68];
ccx q[68], q[76], q[171];
cx q[171], q[77];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[68], q[76]; }
if (c[11]) { x q[171]; }
cx q[69], q[68];
ccx q[68], q[77], q[171];
cx q[171], q[76];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[68], q[77]; }
if (c[11]) { x q[171]; }
cx q[65], q[75];
cx q[67], q[66];
ccx q[66], q[76], q[174];
cx q[174], q[75];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[66], q[76]; }
if (c[14]) { x q[174]; }
cx q[67], q[66];
ccx q[67], q[77], q[174];
cx q[174], q[75];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[67], q[77]; }
if (c[14]) { x q[174]; }
cx q[66], q[76];
cx q[67], q[77];
ccx q[69], q[78], q[173];
cx q[173], q[79];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[69], q[78]; }
if (c[13]) { x q[173]; }
cx q[69], q[68];
ccx q[68], q[79], q[171];
cx q[171], q[78];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[68], q[79]; }
if (c[11]) { x q[171]; }
cx q[69], q[68];
ccx q[68], q[78], q[171];
cx q[171], q[79];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[68], q[78]; }
if (c[11]) { x q[171]; }
cx q[68], q[78];
cx q[69], q[79];
ccx q[104], q[77], q[169];
cx q[169], q[76];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[104], q[77]; }
if (c[9]) { x q[169]; }
cx q[104], q[103];
ccx q[103], q[76], q[169];
cx q[169], q[77];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[103], q[76]; }
if (c[9]) { x q[169]; }
cx q[104], q[103];
ccx q[103], q[77], q[169];
cx q[169], q[76];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[103], q[77]; }
if (c[9]) { x q[169]; }
cx q[100], q[75];
cx q[102], q[101];
ccx q[101], q[76], q[165];
cx q[165], q[75];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[101], q[76]; }
if (c[5]) { x q[165]; }
cx q[102], q[101];
ccx q[102], q[77], q[165];
cx q[165], q[75];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[102], q[77]; }
if (c[5]) { x q[165]; }
cx q[101], q[76];
cx q[102], q[77];
ccx q[104], q[78], q[170];
cx q[170], q[79];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[104], q[78]; }
if (c[10]) { x q[170]; }
cx q[104], q[103];
ccx q[103], q[79], q[169];
cx q[169], q[78];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[103], q[79]; }
if (c[9]) { x q[169]; }
cx q[104], q[103];
ccx q[103], q[78], q[169];
cx q[169], q[79];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[103], q[78]; }
if (c[9]) { x q[169]; }
cx q[103], q[78];
cx q[104], q[79];
rz(0.11250000000000006) q[75];
cx q[78], q[75];
cx q[76], q[75];
rz(-0.11250000000000004) q[75];
cx q[76], q[75];
cx q[78], q[75];
cx q[78], q[75];
cx q[77], q[75];
rz(-0.11249999999999981) q[75];
cx q[77], q[75];
cx q[78], q[75];
cx q[78], q[75];
cx q[77], q[75];
cx q[76], q[75];
rz(-0.11249999999999993) q[75];
cx q[76], q[75];
cx q[77], q[75];
cx q[78], q[75];
cx q[79], q[75];
rz(-0.3375000000000002) q[75];
cx q[79], q[75];
cx q[79], q[75];
cx q[78], q[75];
cx q[76], q[75];
rz(-0.11250000000000002) q[75];
cx q[76], q[75];
cx q[78], q[75];
cx q[79], q[75];
cx q[79], q[75];
cx q[78], q[75];
cx q[77], q[75];
rz(-0.11249999999999999) q[75];
cx q[77], q[75];
cx q[78], q[75];
cx q[79], q[75];
cx q[79], q[75];
cx q[78], q[75];
cx q[77], q[75];
cx q[76], q[75];
rz(-0.1124999999999999) q[75];
cx q[76], q[75];
cx q[77], q[75];
cx q[78], q[75];
cx q[79], q[75];
ccx q[101], q[102], q[165];
cx q[165], q[100];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[101], q[102]; }
if (c[5]) { x q[165]; }
cx q[101], q[100];
cx q[102], q[100];
ccx q[103], q[102], q[165];
cx q[165], q[101];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[103], q[102]; }
if (c[5]) { x q[165]; }
cx q[104], q[103];
ccx q[103], q[101], q[165];
cx q[165], q[102];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[103], q[101]; }
if (c[5]) { x q[165]; }
cx q[104], q[103];
ccx q[104], q[102], q[165];
cx q[165], q[101];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[104], q[102]; }
if (c[5]) { x q[165]; }
swap q[103], q[104];
ccx q[66], q[67], q[174];
cx q[174], q[65];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[66], q[67]; }
if (c[14]) { x q[174]; }
cx q[66], q[65];
cx q[67], q[65];
ccx q[68], q[67], q[174];
cx q[174], q[66];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[68], q[67]; }
if (c[14]) { x q[174]; }
cx q[69], q[68];
ccx q[68], q[66], q[174];
cx q[174], q[67];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[68], q[66]; }
if (c[14]) { x q[174]; }
cx q[69], q[68];
ccx q[69], q[67], q[174];
cx q[174], q[66];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[69], q[67]; }
if (c[14]) { x q[174]; }
swap q[68], q[69];
ccx q[61], q[62], q[175];
cx q[175], q[60];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[61], q[62]; }
if (c[15]) { x q[175]; }
cx q[61], q[60];
cx q[62], q[60];
ccx q[63], q[62], q[175];
cx q[175], q[61];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[63], q[62]; }
if (c[15]) { x q[175]; }
cx q[64], q[63];
ccx q[63], q[61], q[175];
cx q[175], q[62];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[63], q[61]; }
if (c[15]) { x q[175]; }
cx q[64], q[63];
ccx q[64], q[62], q[175];
cx q[175], q[61];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[64], q[62]; }
if (c[15]) { x q[175]; }
swap q[63], q[64];
ccx q[104], q[77], q[166];
cx q[166], q[76];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[104], q[77]; }
if (c[6]) { x q[166]; }
cx q[104], q[103];
ccx q[103], q[76], q[166];
cx q[166], q[77];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[103], q[76]; }
if (c[6]) { x q[166]; }
cx q[104], q[103];
ccx q[103], q[77], q[166];
cx q[166], q[76];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[103], q[77]; }
if (c[6]) { x q[166]; }
cx q[100], q[75];
cx q[102], q[101];
ccx q[101], q[76], q[161];
cx q[161], q[75];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[101], q[76]; }
if (c[1]) { x q[161]; }
cx q[102], q[101];
ccx q[102], q[77], q[161];
cx q[161], q[75];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[102], q[77]; }
if (c[1]) { x q[161]; }
cx q[101], q[76];
cx q[102], q[77];
ccx q[104], q[78], q[167];
cx q[167], q[79];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[104], q[78]; }
if (c[7]) { x q[167]; }
cx q[104], q[103];
ccx q[103], q[79], q[166];
cx q[166], q[78];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[103], q[79]; }
if (c[6]) { x q[166]; }
cx q[104], q[103];
ccx q[103], q[78], q[166];
cx q[166], q[79];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[103], q[78]; }
if (c[6]) { x q[166]; }
cx q[103], q[78];
cx q[104], q[79];
ccx q[69], q[77], q[161];
cx q[161], q[76];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[69], q[77]; }
if (c[1]) { x q[161]; }
cx q[69], q[68];
ccx q[68], q[76], q[161];
cx q[161], q[77];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[68], q[76]; }
if (c[1]) { x q[161]; }
cx q[69], q[68];
ccx q[68], q[77], q[161];
cx q[161], q[76];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[68], q[77]; }
if (c[1]) { x q[161]; }
cx q[65], q[75];
cx q[67], q[66];
ccx q[66], q[76], q[166];
cx q[166], q[75];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[66], q[76]; }
if (c[6]) { x q[166]; }
cx q[67], q[66];
ccx q[67], q[77], q[166];
cx q[166], q[75];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[67], q[77]; }
if (c[6]) { x q[166]; }
cx q[66], q[76];
cx q[67], q[77];
ccx q[69], q[78], q[167];
cx q[167], q[79];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[69], q[78]; }
if (c[7]) { x q[167]; }
cx q[69], q[68];
ccx q[68], q[79], q[161];
cx q[161], q[78];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[68], q[79]; }
if (c[1]) { x q[161]; }
cx q[69], q[68];
ccx q[68], q[78], q[161];
cx q[161], q[79];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[68], q[78]; }
if (c[1]) { x q[161]; }
cx q[68], q[78];
cx q[69], q[79];
ccx q[64], q[77], q[166];
cx q[166], q[76];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[64], q[77]; }
if (c[6]) { x q[166]; }
cx q[64], q[63];
ccx q[63], q[76], q[166];
cx q[166], q[77];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[63], q[76]; }
if (c[6]) { x q[166]; }
cx q[64], q[63];
ccx q[63], q[77], q[166];
cx q[166], q[76];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[63], q[77]; }
if (c[6]) { x q[166]; }
cx q[60], q[75];
cx q[62], q[61];
ccx q[61], q[76], q[161];
cx q[161], q[75];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[61], q[76]; }
if (c[1]) { x q[161]; }
cx q[62], q[61];
ccx q[62], q[77], q[161];
cx q[161], q[75];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[62], q[77]; }
if (c[1]) { x q[161]; }
cx q[61], q[76];
cx q[62], q[77];
ccx q[64], q[78], q[167];
cx q[167], q[79];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[64], q[78]; }
if (c[7]) { x q[167]; }
cx q[64], q[63];
ccx q[63], q[79], q[166];
cx q[166], q[78];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[63], q[79]; }
if (c[6]) { x q[166]; }
cx q[64], q[63];
ccx q[63], q[78], q[166];
cx q[166], q[79];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[63], q[78]; }
if (c[6]) { x q[166]; }
cx q[63], q[78];
cx q[64], q[79];
ccx q[61], q[62], q[161];
cx q[161], q[60];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[61], q[62]; }
if (c[1]) { x q[161]; }
cx q[61], q[60];
cx q[62], q[60];
ccx q[63], q[62], q[161];
cx q[161], q[61];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[63], q[62]; }
if (c[1]) { x q[161]; }
cx q[64], q[63];
ccx q[63], q[61], q[161];
cx q[161], q[62];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[63], q[61]; }
if (c[1]) { x q[161]; }
cx q[64], q[63];
ccx q[64], q[62], q[161];
cx q[161], q[61];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[64], q[62]; }
if (c[1]) { x q[161]; }
swap q[63], q[64];
ccx q[131], q[132], q[165];
cx q[165], q[130];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[131], q[132]; }
if (c[5]) { x q[165]; }
cx q[131], q[130];
cx q[132], q[130];
ccx q[133], q[132], q[165];
cx q[165], q[131];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[133], q[132]; }
if (c[5]) { x q[165]; }
cx q[134], q[133];
ccx q[133], q[131], q[165];
cx q[165], q[132];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[133], q[131]; }
if (c[5]) { x q[165]; }
cx q[134], q[133];
ccx q[134], q[132], q[165];
cx q[165], q[131];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[134], q[132]; }
if (c[5]) { x q[165]; }
swap q[133], q[134];
ccx q[96], q[97], q[171];
cx q[171], q[95];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[96], q[97]; }
if (c[11]) { x q[171]; }
cx q[96], q[95];
cx q[97], q[95];
ccx q[98], q[97], q[171];
cx q[171], q[96];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[98], q[97]; }
if (c[11]) { x q[171]; }
cx q[99], q[98];
ccx q[98], q[96], q[171];
cx q[171], q[97];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[98], q[96]; }
if (c[11]) { x q[171]; }
cx q[99], q[98];
ccx q[99], q[97], q[171];
cx q[171], q[96];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[99], q[97]; }
if (c[11]) { x q[171]; }
swap q[98], q[99];
ccx q[94], q[107], q[171];
cx q[171], q[106];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[94], q[107]; }
if (c[11]) { x q[171]; }
cx q[94], q[93];
ccx q[93], q[106], q[171];
cx q[171], q[107];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[93], q[106]; }
if (c[11]) { x q[171]; }
cx q[94], q[93];
ccx q[93], q[107], q[171];
cx q[171], q[106];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[93], q[107]; }
if (c[11]) { x q[171]; }
cx q[90], q[105];
cx q[92], q[91];
ccx q[91], q[106], q[172];
cx q[172], q[105];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[91], q[106]; }
if (c[12]) { x q[172]; }
cx q[92], q[91];
ccx q[92], q[107], q[172];
cx q[172], q[105];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[92], q[107]; }
if (c[12]) { x q[172]; }
cx q[91], q[106];
cx q[92], q[107];
ccx q[94], q[108], q[174];
cx q[174], q[109];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[94], q[108]; }
if (c[14]) { x q[174]; }
cx q[94], q[93];
ccx q[93], q[109], q[171];
cx q[171], q[108];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[93], q[109]; }
if (c[11]) { x q[171]; }
cx q[94], q[93];
ccx q[93], q[108], q[171];
cx q[171], q[109];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[93], q[108]; }
if (c[11]) { x q[171]; }
cx q[93], q[108];
cx q[94], q[109];
ccx q[99], q[107], q[172];
cx q[172], q[106];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[99], q[107]; }
if (c[12]) { x q[172]; }
cx q[99], q[98];
ccx q[98], q[106], q[172];
cx q[172], q[107];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[98], q[106]; }
if (c[12]) { x q[172]; }
cx q[99], q[98];
ccx q[98], q[107], q[172];
cx q[172], q[106];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[98], q[107]; }
if (c[12]) { x q[172]; }
cx q[95], q[105];
cx q[97], q[96];
ccx q[96], q[106], q[171];
cx q[171], q[105];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[96], q[106]; }
if (c[11]) { x q[171]; }
cx q[97], q[96];
ccx q[97], q[107], q[171];
cx q[171], q[105];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[97], q[107]; }
if (c[11]) { x q[171]; }
cx q[96], q[106];
cx q[97], q[107];
ccx q[99], q[108], q[174];
cx q[174], q[109];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[99], q[108]; }
if (c[14]) { x q[174]; }
cx q[99], q[98];
ccx q[98], q[109], q[172];
cx q[172], q[108];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[98], q[109]; }
if (c[12]) { x q[172]; }
cx q[99], q[98];
ccx q[98], q[108], q[172];
cx q[172], q[109];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[98], q[108]; }
if (c[12]) { x q[172]; }
cx q[98], q[108];
cx q[99], q[109];
ccx q[134], q[107], q[165];
cx q[165], q[106];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[134], q[107]; }
if (c[5]) { x q[165]; }
cx q[134], q[133];
ccx q[133], q[106], q[165];
cx q[165], q[107];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[133], q[106]; }
if (c[5]) { x q[165]; }
cx q[134], q[133];
ccx q[133], q[107], q[165];
cx q[165], q[106];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[133], q[107]; }
if (c[5]) { x q[165]; }
cx q[130], q[105];
cx q[132], q[131];
ccx q[131], q[106], q[169];
cx q[169], q[105];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[131], q[106]; }
if (c[9]) { x q[169]; }
cx q[132], q[131];
ccx q[132], q[107], q[169];
cx q[169], q[105];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[132], q[107]; }
if (c[9]) { x q[169]; }
cx q[131], q[106];
cx q[132], q[107];
ccx q[134], q[108], q[170];
cx q[170], q[109];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[134], q[108]; }
if (c[10]) { x q[170]; }
cx q[134], q[133];
ccx q[133], q[109], q[165];
cx q[165], q[108];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[133], q[109]; }
if (c[5]) { x q[165]; }
cx q[134], q[133];
ccx q[133], q[108], q[165];
cx q[165], q[109];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[133], q[108]; }
if (c[5]) { x q[165]; }
cx q[133], q[108];
cx q[134], q[109];
rz(0.11250000000000006) q[105];
cx q[108], q[105];
cx q[106], q[105];
rz(-0.11250000000000004) q[105];
cx q[106], q[105];
cx q[108], q[105];
cx q[108], q[105];
cx q[107], q[105];
rz(-0.11249999999999981) q[105];
cx q[107], q[105];
cx q[108], q[105];
cx q[108], q[105];
cx q[107], q[105];
cx q[106], q[105];
rz(-0.11249999999999993) q[105];
cx q[106], q[105];
cx q[107], q[105];
cx q[108], q[105];
cx q[109], q[105];
rz(-0.3375000000000002) q[105];
cx q[109], q[105];
cx q[109], q[105];
cx q[108], q[105];
cx q[106], q[105];
rz(-0.11250000000000002) q[105];
cx q[106], q[105];
cx q[108], q[105];
cx q[109], q[105];
cx q[109], q[105];
cx q[108], q[105];
cx q[107], q[105];
rz(-0.11249999999999999) q[105];
cx q[107], q[105];
cx q[108], q[105];
cx q[109], q[105];
cx q[109], q[105];
cx q[108], q[105];
cx q[107], q[105];
cx q[106], q[105];
rz(-0.1124999999999999) q[105];
cx q[106], q[105];
cx q[107], q[105];
cx q[108], q[105];
cx q[109], q[105];
ccx q[131], q[132], q[169];
cx q[169], q[130];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[131], q[132]; }
if (c[9]) { x q[169]; }
cx q[131], q[130];
cx q[132], q[130];
ccx q[133], q[132], q[169];
cx q[169], q[131];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[133], q[132]; }
if (c[9]) { x q[169]; }
cx q[134], q[133];
ccx q[133], q[131], q[169];
cx q[169], q[132];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[133], q[131]; }
if (c[9]) { x q[169]; }
cx q[134], q[133];
ccx q[134], q[132], q[164];
cx q[164], q[131];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[134], q[132]; }
if (c[4]) { x q[164]; }
swap q[133], q[134];
ccx q[96], q[97], q[171];
cx q[171], q[95];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[96], q[97]; }
if (c[11]) { x q[171]; }
cx q[96], q[95];
cx q[97], q[95];
ccx q[98], q[97], q[171];
cx q[171], q[96];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[98], q[97]; }
if (c[11]) { x q[171]; }
cx q[99], q[98];
ccx q[98], q[96], q[171];
cx q[171], q[97];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[98], q[96]; }
if (c[11]) { x q[171]; }
cx q[99], q[98];
ccx q[99], q[97], q[171];
cx q[171], q[96];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[99], q[97]; }
if (c[11]) { x q[171]; }
swap q[98], q[99];
ccx q[91], q[92], q[175];
cx q[175], q[90];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[91], q[92]; }
if (c[15]) { x q[175]; }
cx q[91], q[90];
cx q[92], q[90];
ccx q[93], q[92], q[175];
cx q[175], q[91];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[93], q[92]; }
if (c[15]) { x q[175]; }
cx q[94], q[93];
ccx q[93], q[91], q[175];
cx q[175], q[92];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[93], q[91]; }
if (c[15]) { x q[175]; }
cx q[94], q[93];
ccx q[94], q[92], q[174];
cx q[174], q[91];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[94], q[92]; }
if (c[14]) { x q[174]; }
swap q[93], q[94];
ccx q[134], q[107], q[166];
cx q[166], q[106];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[134], q[107]; }
if (c[6]) { x q[166]; }
cx q[134], q[133];
ccx q[133], q[106], q[166];
cx q[166], q[107];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[133], q[106]; }
if (c[6]) { x q[166]; }
cx q[134], q[133];
ccx q[133], q[107], q[166];
cx q[166], q[106];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[133], q[107]; }
if (c[6]) { x q[166]; }
cx q[130], q[105];
cx q[132], q[131];
ccx q[131], q[106], q[161];
cx q[161], q[105];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[131], q[106]; }
if (c[1]) { x q[161]; }
cx q[132], q[131];
ccx q[132], q[107], q[161];
cx q[161], q[105];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[132], q[107]; }
if (c[1]) { x q[161]; }
cx q[131], q[106];
cx q[132], q[107];
ccx q[134], q[108], q[167];
cx q[167], q[109];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[134], q[108]; }
if (c[7]) { x q[167]; }
cx q[134], q[133];
ccx q[133], q[109], q[166];
cx q[166], q[108];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[133], q[109]; }
if (c[6]) { x q[166]; }
cx q[134], q[133];
ccx q[133], q[108], q[166];
cx q[166], q[109];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[133], q[108]; }
if (c[6]) { x q[166]; }
cx q[133], q[108];
cx q[134], q[109];
ccx q[99], q[107], q[161];
cx q[161], q[106];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[99], q[107]; }
if (c[1]) { x q[161]; }
cx q[99], q[98];
ccx q[98], q[106], q[161];
cx q[161], q[107];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[98], q[106]; }
if (c[1]) { x q[161]; }
cx q[99], q[98];
ccx q[98], q[107], q[161];
cx q[161], q[106];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[98], q[107]; }
if (c[1]) { x q[161]; }
cx q[95], q[105];
cx q[97], q[96];
ccx q[96], q[106], q[166];
cx q[166], q[105];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[96], q[106]; }
if (c[6]) { x q[166]; }
cx q[97], q[96];
ccx q[97], q[107], q[166];
cx q[166], q[105];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[97], q[107]; }
if (c[6]) { x q[166]; }
cx q[96], q[106];
cx q[97], q[107];
ccx q[99], q[108], q[167];
cx q[167], q[109];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[99], q[108]; }
if (c[7]) { x q[167]; }
cx q[99], q[98];
ccx q[98], q[109], q[161];
cx q[161], q[108];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[98], q[109]; }
if (c[1]) { x q[161]; }
cx q[99], q[98];
ccx q[98], q[108], q[161];
cx q[161], q[109];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[98], q[108]; }
if (c[1]) { x q[161]; }
cx q[98], q[108];
cx q[99], q[109];
ccx q[94], q[107], q[166];
cx q[166], q[106];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[94], q[107]; }
if (c[6]) { x q[166]; }
cx q[94], q[93];
ccx q[93], q[106], q[166];
cx q[166], q[107];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[93], q[106]; }
if (c[6]) { x q[166]; }
cx q[94], q[93];
ccx q[93], q[107], q[166];
cx q[166], q[106];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[93], q[107]; }
if (c[6]) { x q[166]; }
cx q[90], q[105];
cx q[92], q[91];
ccx q[91], q[106], q[161];
cx q[161], q[105];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[91], q[106]; }
if (c[1]) { x q[161]; }
cx q[92], q[91];
ccx q[92], q[107], q[161];
cx q[161], q[105];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[92], q[107]; }
if (c[1]) { x q[161]; }
cx q[91], q[106];
cx q[92], q[107];
ccx q[94], q[108], q[167];
cx q[167], q[109];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[94], q[108]; }
if (c[7]) { x q[167]; }
cx q[94], q[93];
ccx q[93], q[109], q[166];
cx q[166], q[108];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[93], q[109]; }
if (c[6]) { x q[166]; }
cx q[94], q[93];
ccx q[93], q[108], q[166];
cx q[166], q[109];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[93], q[108]; }
if (c[6]) { x q[166]; }
cx q[93], q[108];
cx q[94], q[109];
ccx q[91], q[92], q[161];
cx q[161], q[90];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[91], q[92]; }
if (c[1]) { x q[161]; }
cx q[91], q[90];
cx q[92], q[90];
ccx q[93], q[92], q[161];
cx q[161], q[91];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[93], q[92]; }
if (c[1]) { x q[161]; }
cx q[94], q[93];
ccx q[93], q[91], q[161];
cx q[161], q[92];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[93], q[91]; }
if (c[1]) { x q[161]; }
cx q[94], q[93];
ccx q[94], q[92], q[161];
cx q[161], q[91];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[94], q[92]; }
if (c[1]) { x q[161]; }
swap q[93], q[94];
ccx q[151], q[152], q[168];
cx q[168], q[150];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[151], q[152]; }
if (c[8]) { x q[168]; }
cx q[151], q[150];
cx q[152], q[150];
ccx q[153], q[152], q[168];
cx q[168], q[151];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[153], q[152]; }
if (c[8]) { x q[168]; }
cx q[154], q[153];
ccx q[153], q[151], q[168];
cx q[168], q[152];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[153], q[151]; }
if (c[8]) { x q[168]; }
cx q[154], q[153];
ccx q[154], q[152], q[168];
cx q[168], q[151];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[154], q[152]; }
if (c[8]) { x q[168]; }
swap q[153], q[154];
ccx q[116], q[117], q[173];
cx q[173], q[115];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[116], q[117]; }
if (c[13]) { x q[173]; }
cx q[116], q[115];
cx q[117], q[115];
ccx q[118], q[117], q[173];
cx q[173], q[116];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[118], q[117]; }
if (c[13]) { x q[173]; }
cx q[119], q[118];
ccx q[118], q[116], q[173];
cx q[173], q[117];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[118], q[116]; }
if (c[13]) { x q[173]; }
cx q[119], q[118];
ccx q[119], q[117], q[173];
cx q[173], q[116];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[119], q[117]; }
if (c[13]) { x q[173]; }
swap q[118], q[119];
ccx q[114], q[87], q[175];
cx q[175], q[86];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[114], q[87]; }
if (c[15]) { x q[175]; }
cx q[114], q[113];
ccx q[113], q[86], q[173];
cx q[173], q[87];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[113], q[86]; }
if (c[13]) { x q[173]; }
cx q[114], q[113];
ccx q[113], q[87], q[172];
cx q[172], q[86];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[113], q[87]; }
if (c[12]) { x q[172]; }
cx q[110], q[85];
cx q[112], q[111];
ccx q[111], q[86], q[173];
cx q[173], q[85];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[111], q[86]; }
if (c[13]) { x q[173]; }
cx q[112], q[111];
ccx q[112], q[87], q[173];
cx q[173], q[85];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[112], q[87]; }
if (c[13]) { x q[173]; }
cx q[111], q[86];
cx q[112], q[87];
ccx q[114], q[88], q[174];
cx q[174], q[89];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[114], q[88]; }
if (c[14]) { x q[174]; }
cx q[114], q[113];
ccx q[113], q[89], q[172];
cx q[172], q[88];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[113], q[89]; }
if (c[12]) { x q[172]; }
cx q[114], q[113];
ccx q[113], q[88], q[172];
cx q[172], q[89];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[113], q[88]; }
if (c[12]) { x q[172]; }
cx q[113], q[88];
cx q[114], q[89];
ccx q[119], q[87], q[173];
cx q[173], q[86];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[119], q[87]; }
if (c[13]) { x q[173]; }
cx q[119], q[118];
ccx q[118], q[86], q[171];
cx q[171], q[87];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[118], q[86]; }
if (c[11]) { x q[171]; }
cx q[119], q[118];
ccx q[118], q[87], q[171];
cx q[171], q[86];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[118], q[87]; }
if (c[11]) { x q[171]; }
cx q[115], q[85];
cx q[117], q[116];
ccx q[116], q[86], q[173];
cx q[173], q[85];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[116], q[86]; }
if (c[13]) { x q[173]; }
cx q[117], q[116];
ccx q[117], q[87], q[173];
cx q[173], q[85];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[117], q[87]; }
if (c[13]) { x q[173]; }
cx q[116], q[86];
cx q[117], q[87];
ccx q[119], q[88], q[172];
cx q[172], q[89];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[119], q[88]; }
if (c[12]) { x q[172]; }
cx q[119], q[118];
ccx q[118], q[89], q[171];
cx q[171], q[88];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[118], q[89]; }
if (c[11]) { x q[171]; }
cx q[119], q[118];
ccx q[118], q[88], q[171];
cx q[171], q[89];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[118], q[88]; }
if (c[11]) { x q[171]; }
cx q[118], q[88];
cx q[119], q[89];
ccx q[154], q[87], q[168];
cx q[168], q[86];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[154], q[87]; }
if (c[8]) { x q[168]; }
cx q[154], q[153];
ccx q[153], q[86], q[168];
cx q[168], q[87];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[153], q[86]; }
if (c[8]) { x q[168]; }
cx q[154], q[153];
ccx q[153], q[87], q[168];
cx q[168], q[86];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[153], q[87]; }
if (c[8]) { x q[168]; }
cx q[150], q[85];
cx q[152], q[151];
ccx q[151], q[86], q[164];
cx q[164], q[85];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[151], q[86]; }
if (c[4]) { x q[164]; }
cx q[152], q[151];
ccx q[152], q[87], q[164];
cx q[164], q[85];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[152], q[87]; }
if (c[4]) { x q[164]; }
cx q[151], q[86];
cx q[152], q[87];
ccx q[154], q[88], q[169];
cx q[169], q[89];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[154], q[88]; }
if (c[9]) { x q[169]; }
cx q[154], q[153];
ccx q[153], q[89], q[168];
cx q[168], q[88];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[153], q[89]; }
if (c[8]) { x q[168]; }
cx q[154], q[153];
ccx q[153], q[88], q[168];
cx q[168], q[89];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[153], q[88]; }
if (c[8]) { x q[168]; }
cx q[153], q[88];
cx q[154], q[89];
rz(0.11250000000000006) q[85];
cx q[88], q[85];
cx q[86], q[85];
rz(-0.11250000000000004) q[85];
cx q[86], q[85];
cx q[88], q[85];
cx q[88], q[85];
cx q[87], q[85];
rz(-0.11249999999999981) q[85];
cx q[87], q[85];
cx q[88], q[85];
cx q[88], q[85];
cx q[87], q[85];
cx q[86], q[85];
rz(-0.11249999999999993) q[85];
cx q[86], q[85];
cx q[87], q[85];
cx q[88], q[85];
cx q[89], q[85];
rz(-0.3375000000000002) q[85];
cx q[89], q[85];
cx q[89], q[85];
cx q[88], q[85];
cx q[86], q[85];
rz(-0.11250000000000002) q[85];
cx q[86], q[85];
cx q[88], q[85];
cx q[89], q[85];
cx q[89], q[85];
cx q[88], q[85];
cx q[87], q[85];
rz(-0.11249999999999999) q[85];
cx q[87], q[85];
cx q[88], q[85];
cx q[89], q[85];
cx q[89], q[85];
cx q[88], q[85];
cx q[87], q[85];
cx q[86], q[85];
rz(-0.1124999999999999) q[85];
cx q[86], q[85];
cx q[87], q[85];
cx q[88], q[85];
cx q[89], q[85];
ccx q[151], q[152], q[164];
cx q[164], q[150];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[151], q[152]; }
if (c[4]) { x q[164]; }
cx q[151], q[150];
cx q[152], q[150];
ccx q[153], q[152], q[164];
cx q[164], q[151];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[153], q[152]; }
if (c[4]) { x q[164]; }
cx q[154], q[153];
ccx q[153], q[151], q[164];
cx q[164], q[152];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[153], q[151]; }
if (c[4]) { x q[164]; }
cx q[154], q[153];
ccx q[154], q[152], q[164];
cx q[164], q[151];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[154], q[152]; }
if (c[4]) { x q[164]; }
swap q[153], q[154];
ccx q[116], q[117], q[173];
cx q[173], q[115];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[116], q[117]; }
if (c[13]) { x q[173]; }
cx q[116], q[115];
cx q[117], q[115];
ccx q[118], q[117], q[173];
cx q[173], q[116];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[118], q[117]; }
if (c[13]) { x q[173]; }
cx q[119], q[118];
ccx q[118], q[116], q[173];
cx q[173], q[117];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[118], q[116]; }
if (c[13]) { x q[173]; }
cx q[119], q[118];
ccx q[119], q[117], q[173];
cx q[173], q[116];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[119], q[117]; }
if (c[13]) { x q[173]; }
swap q[118], q[119];
ccx q[111], q[112], q[174];
cx q[174], q[110];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[111], q[112]; }
if (c[14]) { x q[174]; }
cx q[111], q[110];
cx q[112], q[110];
ccx q[113], q[112], q[174];
cx q[174], q[111];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[113], q[112]; }
if (c[14]) { x q[174]; }
cx q[114], q[113];
ccx q[113], q[111], q[174];
cx q[174], q[112];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[113], q[111]; }
if (c[14]) { x q[174]; }
cx q[114], q[113];
ccx q[114], q[112], q[172];
cx q[172], q[111];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[114], q[112]; }
if (c[12]) { x q[172]; }
swap q[113], q[114];
ccx q[154], q[87], q[166];
cx q[166], q[86];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[154], q[87]; }
if (c[6]) { x q[166]; }
cx q[154], q[153];
ccx q[153], q[86], q[166];
cx q[166], q[87];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[153], q[86]; }
if (c[6]) { x q[166]; }
cx q[154], q[153];
ccx q[153], q[87], q[166];
cx q[166], q[86];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[153], q[87]; }
if (c[6]) { x q[166]; }
cx q[150], q[85];
cx q[152], q[151];
ccx q[151], q[86], q[161];
cx q[161], q[85];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[151], q[86]; }
if (c[1]) { x q[161]; }
cx q[152], q[151];
ccx q[152], q[87], q[161];
cx q[161], q[85];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[152], q[87]; }
if (c[1]) { x q[161]; }
cx q[151], q[86];
cx q[152], q[87];
ccx q[154], q[88], q[167];
cx q[167], q[89];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[154], q[88]; }
if (c[7]) { x q[167]; }
cx q[154], q[153];
ccx q[153], q[89], q[166];
cx q[166], q[88];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[153], q[89]; }
if (c[6]) { x q[166]; }
cx q[154], q[153];
ccx q[153], q[88], q[163];
cx q[163], q[89];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[153], q[88]; }
if (c[3]) { x q[163]; }
cx q[153], q[88];
cx q[154], q[89];
ccx q[119], q[87], q[161];
cx q[161], q[86];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[119], q[87]; }
if (c[1]) { x q[161]; }
cx q[119], q[118];
ccx q[118], q[86], q[161];
cx q[161], q[87];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[118], q[86]; }
if (c[1]) { x q[161]; }
cx q[119], q[118];
ccx q[118], q[87], q[161];
cx q[161], q[86];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[118], q[87]; }
if (c[1]) { x q[161]; }
cx q[115], q[85];
cx q[117], q[116];
ccx q[116], q[86], q[160];
cx q[160], q[85];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[116], q[86]; }
if (c[0]) { x q[160]; }
cx q[117], q[116];
ccx q[117], q[87], q[160];
cx q[160], q[85];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[117], q[87]; }
if (c[0]) { x q[160]; }
cx q[116], q[86];
cx q[117], q[87];
ccx q[119], q[88], q[163];
cx q[163], q[89];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[119], q[88]; }
if (c[3]) { x q[163]; }
cx q[119], q[118];
ccx q[118], q[89], q[161];
cx q[161], q[88];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[118], q[89]; }
if (c[1]) { x q[161]; }
cx q[119], q[118];
ccx q[118], q[88], q[161];
cx q[161], q[89];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[118], q[88]; }
if (c[1]) { x q[161]; }
cx q[118], q[88];
cx q[119], q[89];
ccx q[114], q[87], q[160];
cx q[160], q[86];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[114], q[87]; }
if (c[0]) { x q[160]; }
cx q[114], q[113];
ccx q[113], q[86], q[160];
cx q[160], q[87];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[113], q[86]; }
if (c[0]) { x q[160]; }
cx q[114], q[113];
ccx q[113], q[87], q[160];
cx q[160], q[86];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[113], q[87]; }
if (c[0]) { x q[160]; }
cx q[110], q[85];
cx q[112], q[111];
ccx q[111], q[86], q[161];
cx q[161], q[85];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[111], q[86]; }
if (c[1]) { x q[161]; }
cx q[112], q[111];
ccx q[112], q[87], q[161];
cx q[161], q[85];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[112], q[87]; }
if (c[1]) { x q[161]; }
cx q[111], q[86];
cx q[112], q[87];
ccx q[114], q[88], q[162];
cx q[162], q[89];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[114], q[88]; }
if (c[2]) { x q[162]; }
cx q[114], q[113];
ccx q[113], q[89], q[160];
cx q[160], q[88];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[113], q[89]; }
if (c[0]) { x q[160]; }
cx q[114], q[113];
ccx q[113], q[88], q[160];
cx q[160], q[89];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[113], q[88]; }
if (c[0]) { x q[160]; }
cx q[113], q[88];
cx q[114], q[89];
ccx q[111], q[112], q[161];
cx q[161], q[110];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[111], q[112]; }
if (c[1]) { x q[161]; }
cx q[111], q[110];
cx q[112], q[110];
ccx q[113], q[112], q[161];
cx q[161], q[111];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[113], q[112]; }
if (c[1]) { x q[161]; }
cx q[114], q[113];
ccx q[113], q[111], q[161];
cx q[161], q[112];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[113], q[111]; }
if (c[1]) { x q[161]; }
cx q[114], q[113];
ccx q[114], q[112], q[161];
cx q[161], q[111];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[114], q[112]; }
if (c[1]) { x q[161]; }
swap q[113], q[114];
ccx q[1], q[2], q[175];
cx q[175], q[0];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[1], q[2]; }
if (c[15]) { x q[175]; }
cx q[1], q[0];
cx q[2], q[0];
ccx q[3], q[2], q[175];
cx q[175], q[1];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[3], q[2]; }
if (c[15]) { x q[175]; }
cx q[4], q[3];
ccx q[3], q[1], q[175];
cx q[175], q[2];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[3], q[1]; }
if (c[15]) { x q[175]; }
cx q[4], q[3];
ccx q[4], q[2], q[175];
cx q[175], q[1];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[4], q[2]; }
if (c[15]) { x q[175]; }
swap q[3], q[4];
ccx q[126], q[127], q[165];
cx q[165], q[125];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[126], q[127]; }
if (c[5]) { x q[165]; }
cx q[126], q[125];
cx q[127], q[125];
ccx q[128], q[127], q[165];
cx q[165], q[126];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[128], q[127]; }
if (c[5]) { x q[165]; }
cx q[129], q[128];
ccx q[128], q[126], q[165];
cx q[165], q[127];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[128], q[126]; }
if (c[5]) { x q[165]; }
cx q[129], q[128];
ccx q[129], q[127], q[165];
cx q[165], q[126];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[129], q[127]; }
if (c[5]) { x q[165]; }
swap q[128], q[129];
ccx q[124], q[137], q[172];
cx q[172], q[136];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[124], q[137]; }
if (c[12]) { x q[172]; }
cx q[124], q[123];
ccx q[123], q[136], q[171];
cx q[171], q[137];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[123], q[136]; }
if (c[11]) { x q[171]; }
cx q[124], q[123];
ccx q[123], q[137], q[171];
cx q[171], q[136];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[123], q[137]; }
if (c[11]) { x q[171]; }
cx q[120], q[135];
cx q[122], q[121];
ccx q[121], q[136], q[172];
cx q[172], q[135];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[121], q[136]; }
if (c[12]) { x q[172]; }
cx q[122], q[121];
ccx q[122], q[137], q[172];
cx q[172], q[135];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[122], q[137]; }
if (c[12]) { x q[172]; }
cx q[121], q[136];
cx q[122], q[137];
ccx q[124], q[138], q[174];
cx q[174], q[139];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[124], q[138]; }
if (c[14]) { x q[174]; }
cx q[124], q[123];
ccx q[123], q[139], q[171];
cx q[171], q[138];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[123], q[139]; }
if (c[11]) { x q[171]; }
cx q[124], q[123];
ccx q[123], q[138], q[171];
cx q[171], q[139];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[123], q[138]; }
if (c[11]) { x q[171]; }
cx q[123], q[138];
cx q[124], q[139];
ccx q[129], q[137], q[165];
cx q[165], q[136];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[129], q[137]; }
if (c[5]) { x q[165]; }
cx q[129], q[128];
ccx q[128], q[136], q[165];
cx q[165], q[137];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[128], q[136]; }
if (c[5]) { x q[165]; }
cx q[129], q[128];
ccx q[128], q[137], q[165];
cx q[165], q[136];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[128], q[137]; }
if (c[5]) { x q[165]; }
cx q[125], q[135];
cx q[127], q[126];
ccx q[126], q[136], q[170];
cx q[170], q[135];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[126], q[136]; }
if (c[10]) { x q[170]; }
cx q[127], q[126];
ccx q[127], q[137], q[170];
cx q[170], q[135];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[127], q[137]; }
if (c[10]) { x q[170]; }
cx q[126], q[136];
cx q[127], q[137];
ccx q[129], q[138], q[171];
cx q[171], q[139];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[129], q[138]; }
if (c[11]) { x q[171]; }
cx q[129], q[128];
ccx q[128], q[139], q[165];
cx q[165], q[138];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[128], q[139]; }
if (c[5]) { x q[165]; }
cx q[129], q[128];
ccx q[128], q[138], q[165];
cx q[165], q[139];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[128], q[138]; }
if (c[5]) { x q[165]; }
cx q[128], q[138];
cx q[129], q[139];
ccx q[4], q[137], q[170];
cx q[170], q[136];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[4], q[137]; }
if (c[10]) { x q[170]; }
cx q[4], q[3];
ccx q[3], q[136], q[170];
cx q[170], q[137];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[3], q[136]; }
if (c[10]) { x q[170]; }
cx q[4], q[3];
ccx q[3], q[137], q[170];
cx q[170], q[136];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[3], q[137]; }
if (c[10]) { x q[170]; }
cx q[0], q[135];
cx q[2], q[1];
ccx q[1], q[136], q[169];
cx q[169], q[135];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[1], q[136]; }
if (c[9]) { x q[169]; }
cx q[2], q[1];
ccx q[2], q[137], q[169];
cx q[169], q[135];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[2], q[137]; }
if (c[9]) { x q[169]; }
cx q[1], q[136];
cx q[2], q[137];
ccx q[4], q[138], q[165];
cx q[165], q[139];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[4], q[138]; }
if (c[5]) { x q[165]; }
cx q[4], q[3];
ccx q[3], q[139], q[165];
cx q[165], q[138];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[3], q[139]; }
if (c[5]) { x q[165]; }
cx q[4], q[3];
ccx q[3], q[138], q[165];
cx q[165], q[139];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[3], q[138]; }
if (c[5]) { x q[165]; }
cx q[3], q[138];
cx q[4], q[139];
rz(0.11250000000000006) q[135];
cx q[138], q[135];
cx q[136], q[135];
rz(-0.11250000000000004) q[135];
cx q[136], q[135];
cx q[138], q[135];
cx q[138], q[135];
cx q[137], q[135];
rz(-0.11249999999999981) q[135];
cx q[137], q[135];
cx q[138], q[135];
cx q[138], q[135];
cx q[137], q[135];
cx q[136], q[135];
rz(-0.11249999999999993) q[135];
cx q[136], q[135];
cx q[137], q[135];
cx q[138], q[135];
cx q[139], q[135];
rz(-0.3375000000000002) q[135];
cx q[139], q[135];
cx q[139], q[135];
cx q[138], q[135];
cx q[136], q[135];
rz(-0.11250000000000002) q[135];
cx q[136], q[135];
cx q[138], q[135];
cx q[139], q[135];
cx q[139], q[135];
cx q[138], q[135];
cx q[137], q[135];
rz(-0.11249999999999999) q[135];
cx q[137], q[135];
cx q[138], q[135];
cx q[139], q[135];
cx q[139], q[135];
cx q[138], q[135];
cx q[137], q[135];
cx q[136], q[135];
rz(-0.1124999999999999) q[135];
cx q[136], q[135];
cx q[137], q[135];
cx q[138], q[135];
cx q[139], q[135];
ccx q[1], q[2], q[168];
cx q[168], q[0];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[1], q[2]; }
if (c[8]) { x q[168]; }
cx q[1], q[0];
cx q[2], q[0];
ccx q[3], q[2], q[168];
cx q[168], q[1];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[3], q[2]; }
if (c[8]) { x q[168]; }
cx q[4], q[3];
ccx q[3], q[1], q[168];
cx q[168], q[2];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[3], q[1]; }
if (c[8]) { x q[168]; }
cx q[4], q[3];
ccx q[4], q[2], q[168];
cx q[168], q[1];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[4], q[2]; }
if (c[8]) { x q[168]; }
swap q[3], q[4];
ccx q[126], q[127], q[171];
cx q[171], q[125];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[126], q[127]; }
if (c[11]) { x q[171]; }
cx q[126], q[125];
cx q[127], q[125];
ccx q[128], q[127], q[171];
cx q[171], q[126];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[128], q[127]; }
if (c[11]) { x q[171]; }
cx q[129], q[128];
ccx q[128], q[126], q[171];
cx q[171], q[127];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[128], q[126]; }
if (c[11]) { x q[171]; }
cx q[129], q[128];
ccx q[129], q[127], q[170];
cx q[170], q[126];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[129], q[127]; }
if (c[10]) { x q[170]; }
swap q[128], q[129];
ccx q[121], q[122], q[172];
cx q[172], q[120];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[121], q[122]; }
if (c[12]) { x q[172]; }
cx q[121], q[120];
cx q[122], q[120];
ccx q[123], q[122], q[172];
cx q[172], q[121];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[123], q[122]; }
if (c[12]) { x q[172]; }
cx q[124], q[123];
ccx q[123], q[121], q[172];
cx q[172], q[122];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[123], q[121]; }
if (c[12]) { x q[172]; }
cx q[124], q[123];
ccx q[124], q[122], q[172];
cx q[172], q[121];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[124], q[122]; }
if (c[12]) { x q[172]; }
swap q[123], q[124];
ccx q[4], q[137], q[168];
cx q[168], q[136];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[4], q[137]; }
if (c[8]) { x q[168]; }
cx q[4], q[3];
ccx q[3], q[136], q[168];
cx q[168], q[137];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[3], q[136]; }
if (c[8]) { x q[168]; }
cx q[4], q[3];
ccx q[3], q[137], q[168];
cx q[168], q[136];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[3], q[137]; }
if (c[8]) { x q[168]; }
cx q[0], q[135];
cx q[2], q[1];
ccx q[1], q[136], q[167];
cx q[167], q[135];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[1], q[136]; }
if (c[7]) { x q[167]; }
cx q[2], q[1];
ccx q[2], q[137], q[166];
cx q[166], q[135];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[2], q[137]; }
if (c[6]) { x q[166]; }
cx q[1], q[136];
cx q[2], q[137];
ccx q[4], q[138], q[164];
cx q[164], q[139];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[4], q[138]; }
if (c[4]) { x q[164]; }
cx q[4], q[3];
ccx q[3], q[139], q[164];
cx q[164], q[138];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[3], q[139]; }
if (c[4]) { x q[164]; }
cx q[4], q[3];
ccx q[3], q[138], q[164];
cx q[164], q[139];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[3], q[138]; }
if (c[4]) { x q[164]; }
cx q[3], q[138];
cx q[4], q[139];
ccx q[129], q[137], q[166];
cx q[166], q[136];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[129], q[137]; }
if (c[6]) { x q[166]; }
cx q[129], q[128];
ccx q[128], q[136], q[166];
cx q[166], q[137];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[128], q[136]; }
if (c[6]) { x q[166]; }
cx q[129], q[128];
ccx q[128], q[137], q[166];
cx q[166], q[136];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[128], q[137]; }
if (c[6]) { x q[166]; }
cx q[125], q[135];
cx q[127], q[126];
ccx q[126], q[136], q[163];
cx q[163], q[135];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[126], q[136]; }
if (c[3]) { x q[163]; }
cx q[127], q[126];
ccx q[127], q[137], q[163];
cx q[163], q[135];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[127], q[137]; }
if (c[3]) { x q[163]; }
cx q[126], q[136];
cx q[127], q[137];
ccx q[129], q[138], q[164];
cx q[164], q[139];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[129], q[138]; }
if (c[4]) { x q[164]; }
cx q[129], q[128];
ccx q[128], q[139], q[164];
cx q[164], q[138];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[128], q[139]; }
if (c[4]) { x q[164]; }
cx q[129], q[128];
ccx q[128], q[138], q[164];
cx q[164], q[139];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[128], q[138]; }
if (c[4]) { x q[164]; }
cx q[128], q[138];
cx q[129], q[139];
ccx q[124], q[137], q[163];
cx q[163], q[136];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[124], q[137]; }
if (c[3]) { x q[163]; }
cx q[124], q[123];
ccx q[123], q[136], q[163];
cx q[163], q[137];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[123], q[136]; }
if (c[3]) { x q[163]; }
cx q[124], q[123];
ccx q[123], q[137], q[163];
cx q[163], q[136];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[123], q[137]; }
if (c[3]) { x q[163]; }
cx q[120], q[135];
cx q[122], q[121];
ccx q[121], q[136], q[162];
cx q[162], q[135];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[121], q[136]; }
if (c[2]) { x q[162]; }
cx q[122], q[121];
ccx q[122], q[137], q[162];
cx q[162], q[135];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[122], q[137]; }
if (c[2]) { x q[162]; }
cx q[121], q[136];
cx q[122], q[137];
ccx q[124], q[138], q[164];
cx q[164], q[139];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[124], q[138]; }
if (c[4]) { x q[164]; }
cx q[124], q[123];
ccx q[123], q[139], q[163];
cx q[163], q[138];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[123], q[139]; }
if (c[3]) { x q[163]; }
cx q[124], q[123];
ccx q[123], q[138], q[163];
cx q[163], q[139];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[123], q[138]; }
if (c[3]) { x q[163]; }
cx q[123], q[138];
cx q[124], q[139];
ccx q[121], q[122], q[160];
cx q[160], q[120];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[121], q[122]; }
if (c[0]) { x q[160]; }
cx q[121], q[120];
cx q[122], q[120];
ccx q[123], q[122], q[160];
cx q[160], q[121];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[123], q[122]; }
if (c[0]) { x q[160]; }
cx q[124], q[123];
ccx q[123], q[121], q[160];
cx q[160], q[122];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[123], q[121]; }
if (c[0]) { x q[160]; }
cx q[124], q[123];
ccx q[124], q[122], q[160];
cx q[160], q[121];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[124], q[122]; }
if (c[0]) { x q[160]; }
swap q[123], q[124];
ccx q[21], q[22], q[175];
cx q[175], q[20];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[21], q[22]; }
if (c[15]) { x q[175]; }
cx q[21], q[20];
cx q[22], q[20];
ccx q[23], q[22], q[175];
cx q[175], q[21];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[23], q[22]; }
if (c[15]) { x q[175]; }
cx q[24], q[23];
ccx q[23], q[21], q[175];
cx q[175], q[22];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[23], q[21]; }
if (c[15]) { x q[175]; }
cx q[24], q[23];
ccx q[24], q[22], q[175];
cx q[175], q[21];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[24], q[22]; }
if (c[15]) { x q[175]; }
swap q[23], q[24];
ccx q[146], q[147], q[173];
cx q[173], q[145];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[146], q[147]; }
if (c[13]) { x q[173]; }
cx q[146], q[145];
cx q[147], q[145];
ccx q[148], q[147], q[173];
cx q[173], q[146];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[148], q[147]; }
if (c[13]) { x q[173]; }
cx q[149], q[148];
ccx q[148], q[146], q[173];
cx q[173], q[147];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[148], q[146]; }
if (c[13]) { x q[173]; }
cx q[149], q[148];
ccx q[149], q[147], q[173];
cx q[173], q[146];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[149], q[147]; }
if (c[13]) { x q[173]; }
swap q[148], q[149];
ccx q[144], q[157], q[172];
cx q[172], q[156];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[144], q[157]; }
if (c[12]) { x q[172]; }
cx q[144], q[143];
ccx q[143], q[156], q[172];
cx q[172], q[157];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[143], q[156]; }
if (c[12]) { x q[172]; }
cx q[144], q[143];
ccx q[143], q[157], q[172];
cx q[172], q[156];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[143], q[157]; }
if (c[12]) { x q[172]; }
cx q[140], q[155];
cx q[142], q[141];
ccx q[141], q[156], q[173];
cx q[173], q[155];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[141], q[156]; }
if (c[13]) { x q[173]; }
cx q[142], q[141];
ccx q[142], q[157], q[173];
cx q[173], q[155];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[142], q[157]; }
if (c[13]) { x q[173]; }
cx q[141], q[156];
cx q[142], q[157];
ccx q[144], q[158], q[174];
cx q[174], q[159];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[144], q[158]; }
if (c[14]) { x q[174]; }
cx q[144], q[143];
ccx q[143], q[159], q[172];
cx q[172], q[158];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[143], q[159]; }
if (c[12]) { x q[172]; }
cx q[144], q[143];
ccx q[143], q[158], q[172];
cx q[172], q[159];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[143], q[158]; }
if (c[12]) { x q[172]; }
cx q[143], q[158];
cx q[144], q[159];
ccx q[149], q[157], q[173];
cx q[173], q[156];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[149], q[157]; }
if (c[13]) { x q[173]; }
cx q[149], q[148];
ccx q[148], q[156], q[173];
cx q[173], q[157];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[148], q[156]; }
if (c[13]) { x q[173]; }
cx q[149], q[148];
ccx q[148], q[157], q[173];
cx q[173], q[156];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[148], q[157]; }
if (c[13]) { x q[173]; }
cx q[145], q[155];
cx q[147], q[146];
ccx q[146], q[156], q[172];
cx q[172], q[155];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[146], q[156]; }
if (c[12]) { x q[172]; }
cx q[147], q[146];
ccx q[147], q[157], q[172];
cx q[172], q[155];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[147], q[157]; }
if (c[12]) { x q[172]; }
cx q[146], q[156];
cx q[147], q[157];
ccx q[149], q[158], q[174];
cx q[174], q[159];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[149], q[158]; }
if (c[14]) { x q[174]; }
cx q[149], q[148];
ccx q[148], q[159], q[173];
cx q[173], q[158];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[148], q[159]; }
if (c[13]) { x q[173]; }
cx q[149], q[148];
ccx q[148], q[158], q[173];
cx q[173], q[159];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[148], q[158]; }
if (c[13]) { x q[173]; }
cx q[148], q[158];
cx q[149], q[159];
ccx q[24], q[157], q[172];
cx q[172], q[156];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[24], q[157]; }
if (c[12]) { x q[172]; }
cx q[24], q[23];
ccx q[23], q[156], q[172];
cx q[172], q[157];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[23], q[156]; }
if (c[12]) { x q[172]; }
cx q[24], q[23];
ccx q[23], q[157], q[172];
cx q[172], q[156];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[23], q[157]; }
if (c[12]) { x q[172]; }
cx q[20], q[155];
cx q[22], q[21];
ccx q[21], q[156], q[173];
cx q[173], q[155];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[21], q[156]; }
if (c[13]) { x q[173]; }
cx q[22], q[21];
ccx q[22], q[157], q[173];
cx q[173], q[155];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[22], q[157]; }
if (c[13]) { x q[173]; }
cx q[21], q[156];
cx q[22], q[157];
ccx q[24], q[158], q[174];
cx q[174], q[159];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[24], q[158]; }
if (c[14]) { x q[174]; }
cx q[24], q[23];
ccx q[23], q[159], q[172];
cx q[172], q[158];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[23], q[159]; }
if (c[12]) { x q[172]; }
cx q[24], q[23];
ccx q[23], q[158], q[172];
cx q[172], q[159];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[23], q[158]; }
if (c[12]) { x q[172]; }
cx q[23], q[158];
cx q[24], q[159];
rz(0.11250000000000006) q[155];
cx q[158], q[155];
cx q[156], q[155];
rz(-0.11250000000000004) q[155];
cx q[156], q[155];
cx q[158], q[155];
cx q[158], q[155];
cx q[157], q[155];
rz(-0.11249999999999981) q[155];
cx q[157], q[155];
cx q[158], q[155];
cx q[158], q[155];
cx q[157], q[155];
cx q[156], q[155];
rz(-0.11249999999999993) q[155];
cx q[156], q[155];
cx q[157], q[155];
cx q[158], q[155];
cx q[159], q[155];
rz(-0.3375000000000002) q[155];
cx q[159], q[155];
cx q[159], q[155];
cx q[158], q[155];
cx q[156], q[155];
rz(-0.11250000000000002) q[155];
cx q[156], q[155];
cx q[158], q[155];
cx q[159], q[155];
cx q[159], q[155];
cx q[158], q[155];
cx q[157], q[155];
rz(-0.11249999999999999) q[155];
cx q[157], q[155];
cx q[158], q[155];
cx q[159], q[155];
cx q[159], q[155];
cx q[158], q[155];
cx q[157], q[155];
cx q[156], q[155];
rz(-0.1124999999999999) q[155];
cx q[156], q[155];
cx q[157], q[155];
cx q[158], q[155];
cx q[159], q[155];
ccx q[21], q[22], q[173];
cx q[173], q[20];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[21], q[22]; }
if (c[13]) { x q[173]; }
cx q[21], q[20];
cx q[22], q[20];
ccx q[23], q[22], q[173];
cx q[173], q[21];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[23], q[22]; }
if (c[13]) { x q[173]; }
cx q[24], q[23];
ccx q[23], q[21], q[173];
cx q[173], q[22];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[23], q[21]; }
if (c[13]) { x q[173]; }
cx q[24], q[23];
ccx q[24], q[22], q[173];
cx q[173], q[21];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[24], q[22]; }
if (c[13]) { x q[173]; }
swap q[23], q[24];
ccx q[146], q[147], q[175];
cx q[175], q[145];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[146], q[147]; }
if (c[15]) { x q[175]; }
cx q[146], q[145];
cx q[147], q[145];
ccx q[148], q[147], q[175];
cx q[175], q[146];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[148], q[147]; }
if (c[15]) { x q[175]; }
cx q[149], q[148];
ccx q[148], q[146], q[175];
cx q[175], q[147];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[148], q[146]; }
if (c[15]) { x q[175]; }
cx q[149], q[148];
ccx q[149], q[147], q[174];
cx q[174], q[146];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[149], q[147]; }
if (c[14]) { x q[174]; }
swap q[148], q[149];
ccx q[141], q[142], q[175];
cx q[175], q[140];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[141], q[142]; }
if (c[15]) { x q[175]; }
cx q[141], q[140];
cx q[142], q[140];
ccx q[143], q[142], q[174];
cx q[174], q[141];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[143], q[142]; }
if (c[14]) { x q[174]; }
cx q[144], q[143];
ccx q[143], q[141], q[172];
cx q[172], q[142];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[143], q[141]; }
if (c[12]) { x q[172]; }
cx q[144], q[143];
ccx q[144], q[142], q[172];
cx q[172], q[141];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[144], q[142]; }
if (c[12]) { x q[172]; }
swap q[143], q[144];
ccx q[24], q[157], q[165];
cx q[165], q[156];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[24], q[157]; }
if (c[5]) { x q[165]; }
cx q[24], q[23];
ccx q[23], q[156], q[165];
cx q[165], q[157];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[23], q[156]; }
if (c[5]) { x q[165]; }
cx q[24], q[23];
ccx q[23], q[157], q[165];
cx q[165], q[156];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[23], q[157]; }
if (c[5]) { x q[165]; }
cx q[20], q[155];
cx q[22], q[21];
ccx q[21], q[156], q[169];
cx q[169], q[155];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[21], q[156]; }
if (c[9]) { x q[169]; }
cx q[22], q[21];
ccx q[22], q[157], q[169];
cx q[169], q[155];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[22], q[157]; }
if (c[9]) { x q[169]; }
cx q[21], q[156];
cx q[22], q[157];
ccx q[24], q[158], q[173];
cx q[173], q[159];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[24], q[158]; }
if (c[13]) { x q[173]; }
cx q[24], q[23];
ccx q[23], q[159], q[165];
cx q[165], q[158];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[23], q[159]; }
if (c[5]) { x q[165]; }
cx q[24], q[23];
ccx q[23], q[158], q[165];
cx q[165], q[159];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[23], q[158]; }
if (c[5]) { x q[165]; }
cx q[23], q[158];
cx q[24], q[159];
ccx q[149], q[157], q[169];
cx q[169], q[156];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[149], q[157]; }
if (c[9]) { x q[169]; }
cx q[149], q[148];
ccx q[148], q[156], q[169];
cx q[169], q[157];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[148], q[156]; }
if (c[9]) { x q[169]; }
cx q[149], q[148];
ccx q[148], q[157], q[169];
cx q[169], q[156];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[148], q[157]; }
if (c[9]) { x q[169]; }
cx q[145], q[155];
cx q[147], q[146];
ccx q[146], q[156], q[168];
cx q[168], q[155];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[146], q[156]; }
if (c[8]) { x q[168]; }
cx q[147], q[146];
ccx q[147], q[157], q[168];
cx q[168], q[155];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[147], q[157]; }
if (c[8]) { x q[168]; }
cx q[146], q[156];
cx q[147], q[157];
ccx q[149], q[158], q[165];
cx q[165], q[159];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[149], q[158]; }
if (c[5]) { x q[165]; }
cx q[149], q[148];
ccx q[148], q[159], q[165];
cx q[165], q[158];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[148], q[159]; }
if (c[5]) { x q[165]; }
cx q[149], q[148];
ccx q[148], q[158], q[165];
cx q[165], q[159];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[148], q[158]; }
if (c[5]) { x q[165]; }
cx q[148], q[158];
cx q[149], q[159];
ccx q[144], q[157], q[168];
cx q[168], q[156];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[144], q[157]; }
if (c[8]) { x q[168]; }
cx q[144], q[143];
ccx q[143], q[156], q[168];
cx q[168], q[157];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[143], q[156]; }
if (c[8]) { x q[168]; }
cx q[144], q[143];
ccx q[143], q[157], q[168];
cx q[168], q[156];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[143], q[157]; }
if (c[8]) { x q[168]; }
cx q[140], q[155];
cx q[142], q[141];
ccx q[141], q[156], q[166];
cx q[166], q[155];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[141], q[156]; }
if (c[6]) { x q[166]; }
cx q[142], q[141];
ccx q[142], q[157], q[166];
cx q[166], q[155];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[142], q[157]; }
if (c[6]) { x q[166]; }
cx q[141], q[156];
cx q[142], q[157];
ccx q[144], q[158], q[165];
cx q[165], q[159];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[144], q[158]; }
if (c[5]) { x q[165]; }
cx q[144], q[143];
ccx q[143], q[159], q[165];
cx q[165], q[158];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[143], q[159]; }
if (c[5]) { x q[165]; }
cx q[144], q[143];
ccx q[143], q[158], q[165];
cx q[165], q[159];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[143], q[158]; }
if (c[5]) { x q[165]; }
cx q[143], q[158];
cx q[144], q[159];
ccx q[141], q[142], q[166];
cx q[166], q[140];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[141], q[142]; }
if (c[6]) { x q[166]; }
cx q[141], q[140];
cx q[142], q[140];
ccx q[143], q[142], q[166];
cx q[166], q[141];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[143], q[142]; }
if (c[6]) { x q[166]; }
cx q[144], q[143];
ccx q[143], q[141], q[166];
cx q[166], q[142];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[143], q[141]; }
if (c[6]) { x q[166]; }
cx q[144], q[143];
ccx q[144], q[142], q[166];
cx q[166], q[141];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[144], q[142]; }
if (c[6]) { x q[166]; }
swap q[143], q[144];
h q[0];
sdg q[1];
cz q[1], q[2];
cx q[2], q[1];
h q[1];
cx q[1], q[2];
cx q[4], q[3];
ccx q[0], q[3], q[160];
cx q[4], q[3];
sdg q[1];
h q[1];
tdg q[1];
h q[1];
s q[1];
cz q[4], q[1];
sdg q[1];
h q[1];
t q[1];
h q[1];
s q[1];
z q[1];
t q[1];
cx q[160], q[1];
s q[1];
t q[1];
sdg q[1];
h q[1];
t q[1];
h q[1];
s q[1];
cx q[160], q[1];
sdg q[1];
h q[1];
sdg q[1];
h q[1];
s q[1];
cz q[4], q[1];
sdg q[1];
h q[1];
t q[1];
h q[1];
s q[1];
cx q[4], q[3];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[0], q[3]; }
if (c[0]) { x q[160]; }
cx q[4], q[3];
cx q[1], q[2];
h q[1];
cx q[2], q[1];
cz q[1], q[2];
s q[1];
h q[1];
h q[2];
cx q[4], q[3];
sdg q[4];
h q[4];
tdg q[4];
h q[4];
s q[4];
cz q[3], q[4];
sdg q[4];
h q[4];
t q[4];
h q[4];
s q[4];
cx q[4], q[3];
cx q[4], q[3];
sdg q[3];
h q[3];
rz(-0.9553166181245092) q[3];
h q[3];
s q[3];
cx q[4], q[3];
sdg q[3];
h q[3];
rz(-0.9553166181245092) q[3];
h q[3];
s q[3];
s q[4];
cx q[4], q[3];
sdg q[4];
h q[4];
tdg q[4];
h q[4];
s q[4];
cz q[3], q[4];
sdg q[4];
h q[4];
t q[4];
h q[4];
s q[4];
cx q[4], q[3];
x q[1];
x q[2];
x q[0];
ccx q[1], q[2], q[160];
ccx q[160], q[0], q[161];
x q[0];
rz(0.021093750000000043) q[0];
cx q[3], q[4];
rz(-0.18984375000000042) q[4];
cx q[3], q[4];
cx q[0], q[4];
cx q[3], q[4];
rz(0.0632812500000004) q[4];
cx q[3], q[4];
cx q[0], q[4];
rz(0.04218750000000009) q[161];
cx q[3], q[161];
cx q[4], q[161];
rz(0.12656250000000038) q[161];
cx q[4], q[161];
cx q[3], q[161];
x q[0];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[160], q[0]; }
if (c[1]) { x q[161]; }
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[1], q[2]; }
if (c[0]) { x q[160]; }
x q[0];
x q[2];
x q[1];
cx q[4], q[3];
sdg q[4];
h q[4];
tdg q[4];
h q[4];
s q[4];
cz q[3], q[4];
sdg q[4];
h q[4];
t q[4];
h q[4];
s q[4];
cx q[4], q[3];
sdg q[4];
sdg q[3];
h q[3];
rz(0.9553166181245092) q[3];
h q[3];
s q[3];
cx q[4], q[3];
sdg q[3];
h q[3];
rz(0.9553166181245092) q[3];
h q[3];
s q[3];
cx q[4], q[3];
cx q[4], q[3];
sdg q[4];
h q[4];
tdg q[4];
h q[4];
s q[4];
cz q[3], q[4];
sdg q[4];
h q[4];
t q[4];
h q[4];
s q[4];
cx q[4], q[3];
h q[1];
h q[2];
sdg q[1];
cz q[1], q[2];
cx q[2], q[1];
h q[1];
cx q[1], q[2];
cx q[4], q[3];
ccx q[0], q[3], q[160];
cx q[4], q[3];
sdg q[1];
h q[1];
tdg q[1];
h q[1];
s q[1];
cz q[4], q[1];
sdg q[1];
h q[1];
s q[1];
h q[1];
s q[1];
cx q[160], q[1];
sdg q[1];
h q[1];
tdg q[1];
h q[1];
s q[1];
tdg q[1];
sdg q[1];
cx q[160], q[1];
tdg q[1];
z q[1];
sdg q[1];
h q[1];
tdg q[1];
h q[1];
s q[1];
cz q[4], q[1];
sdg q[1];
h q[1];
t q[1];
h q[1];
s q[1];
cx q[4], q[3];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[0], q[3]; }
if (c[0]) { x q[160]; }
cx q[4], q[3];
cx q[1], q[2];
h q[1];
cx q[2], q[1];
cz q[1], q[2];
s q[1];
h q[0];
h q[5];
sdg q[6];
cz q[6], q[7];
cx q[7], q[6];
h q[6];
cx q[6], q[7];
cx q[9], q[8];
ccx q[5], q[8], q[162];
cx q[9], q[8];
sdg q[6];
h q[6];
tdg q[6];
h q[6];
s q[6];
cz q[9], q[6];
sdg q[6];
h q[6];
t q[6];
h q[6];
s q[6];
z q[6];
t q[6];
cx q[162], q[6];
s q[6];
t q[6];
sdg q[6];
h q[6];
t q[6];
h q[6];
s q[6];
cx q[162], q[6];
sdg q[6];
h q[6];
sdg q[6];
h q[6];
s q[6];
cz q[9], q[6];
sdg q[6];
h q[6];
t q[6];
h q[6];
s q[6];
cx q[9], q[8];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[5], q[8]; }
if (c[2]) { x q[162]; }
cx q[9], q[8];
cx q[6], q[7];
h q[6];
cx q[7], q[6];
cz q[6], q[7];
s q[6];
h q[6];
h q[7];
cx q[9], q[8];
sdg q[9];
h q[9];
tdg q[9];
h q[9];
s q[9];
cz q[8], q[9];
sdg q[9];
h q[9];
t q[9];
h q[9];
s q[9];
cx q[9], q[8];
cx q[9], q[8];
sdg q[8];
h q[8];
rz(-0.9553166181245092) q[8];
h q[8];
s q[8];
cx q[9], q[8];
sdg q[8];
h q[8];
rz(-0.9553166181245092) q[8];
h q[8];
s q[8];
s q[9];
cx q[9], q[8];
sdg q[9];
h q[9];
tdg q[9];
h q[9];
s q[9];
cz q[8], q[9];
sdg q[9];
h q[9];
t q[9];
h q[9];
s q[9];
cx q[9], q[8];
x q[6];
x q[7];
x q[5];
ccx q[6], q[7], q[162];
ccx q[162], q[5], q[163];
x q[5];
rz(0.021093750000000043) q[5];
cx q[8], q[9];
rz(-0.18984375000000042) q[9];
cx q[8], q[9];
cx q[5], q[9];
cx q[8], q[9];
rz(0.0632812500000004) q[9];
cx q[8], q[9];
cx q[5], q[9];
rz(0.04218750000000009) q[163];
cx q[8], q[163];
cx q[9], q[163];
rz(0.12656250000000038) q[163];
cx q[9], q[163];
cx q[8], q[163];
x q[5];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[162], q[5]; }
if (c[3]) { x q[163]; }
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[6], q[7]; }
if (c[2]) { x q[162]; }
x q[5];
x q[7];
x q[6];
cx q[9], q[8];
sdg q[9];
h q[9];
tdg q[9];
h q[9];
s q[9];
cz q[8], q[9];
sdg q[9];
h q[9];
t q[9];
h q[9];
s q[9];
cx q[9], q[8];
sdg q[9];
sdg q[8];
h q[8];
rz(0.9553166181245092) q[8];
h q[8];
s q[8];
cx q[9], q[8];
sdg q[8];
h q[8];
rz(0.9553166181245092) q[8];
h q[8];
s q[8];
cx q[9], q[8];
cx q[9], q[8];
sdg q[9];
h q[9];
tdg q[9];
h q[9];
s q[9];
cz q[8], q[9];
sdg q[9];
h q[9];
t q[9];
h q[9];
s q[9];
cx q[9], q[8];
h q[6];
h q[7];
sdg q[6];
cz q[6], q[7];
cx q[7], q[6];
h q[6];
cx q[6], q[7];
cx q[9], q[8];
ccx q[5], q[8], q[162];
cx q[9], q[8];
sdg q[6];
h q[6];
tdg q[6];
h q[6];
s q[6];
cz q[9], q[6];
sdg q[6];
h q[6];
s q[6];
h q[6];
s q[6];
cx q[162], q[6];
sdg q[6];
h q[6];
tdg q[6];
h q[6];
s q[6];
tdg q[6];
sdg q[6];
cx q[162], q[6];
tdg q[6];
z q[6];
sdg q[6];
h q[6];
tdg q[6];
h q[6];
s q[6];
cz q[9], q[6];
sdg q[6];
h q[6];
t q[6];
h q[6];
s q[6];
cx q[9], q[8];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[5], q[8]; }
if (c[2]) { x q[162]; }
cx q[9], q[8];
cx q[6], q[7];
h q[6];
cx q[7], q[6];
cz q[6], q[7];
s q[6];
h q[5];
h q[10];
sdg q[11];
cz q[11], q[12];
cx q[12], q[11];
h q[11];
cx q[11], q[12];
cx q[14], q[13];
ccx q[10], q[13], q[164];
cx q[14], q[13];
sdg q[11];
h q[11];
tdg q[11];
h q[11];
s q[11];
cz q[14], q[11];
sdg q[11];
h q[11];
t q[11];
h q[11];
s q[11];
z q[11];
t q[11];
cx q[164], q[11];
s q[11];
t q[11];
sdg q[11];
h q[11];
t q[11];
h q[11];
s q[11];
cx q[164], q[11];
sdg q[11];
h q[11];
sdg q[11];
h q[11];
s q[11];
cz q[14], q[11];
sdg q[11];
h q[11];
t q[11];
h q[11];
s q[11];
cx q[14], q[13];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[10], q[13]; }
if (c[4]) { x q[164]; }
cx q[14], q[13];
cx q[11], q[12];
h q[11];
cx q[12], q[11];
cz q[11], q[12];
s q[11];
h q[11];
h q[12];
cx q[14], q[13];
sdg q[14];
h q[14];
tdg q[14];
h q[14];
s q[14];
cz q[13], q[14];
sdg q[14];
h q[14];
t q[14];
h q[14];
s q[14];
cx q[14], q[13];
cx q[14], q[13];
sdg q[13];
h q[13];
rz(-0.9553166181245092) q[13];
h q[13];
s q[13];
cx q[14], q[13];
sdg q[13];
h q[13];
rz(-0.9553166181245092) q[13];
h q[13];
s q[13];
s q[14];
cx q[14], q[13];
sdg q[14];
h q[14];
tdg q[14];
h q[14];
s q[14];
cz q[13], q[14];
sdg q[14];
h q[14];
t q[14];
h q[14];
s q[14];
cx q[14], q[13];
x q[11];
x q[12];
x q[10];
ccx q[11], q[12], q[164];
ccx q[164], q[10], q[165];
x q[10];
rz(0.021093750000000043) q[10];
cx q[13], q[14];
rz(-0.18984375000000042) q[14];
cx q[13], q[14];
cx q[10], q[14];
cx q[13], q[14];
rz(0.0632812500000004) q[14];
cx q[13], q[14];
cx q[10], q[14];
rz(0.04218750000000009) q[165];
cx q[13], q[165];
cx q[14], q[165];
rz(0.12656250000000038) q[165];
cx q[14], q[165];
cx q[13], q[165];
x q[10];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[164], q[10]; }
if (c[5]) { x q[165]; }
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[11], q[12]; }
if (c[4]) { x q[164]; }
x q[10];
x q[12];
x q[11];
cx q[14], q[13];
sdg q[14];
h q[14];
tdg q[14];
h q[14];
s q[14];
cz q[13], q[14];
sdg q[14];
h q[14];
t q[14];
h q[14];
s q[14];
cx q[14], q[13];
sdg q[14];
sdg q[13];
h q[13];
rz(0.9553166181245092) q[13];
h q[13];
s q[13];
cx q[14], q[13];
sdg q[13];
h q[13];
rz(0.9553166181245092) q[13];
h q[13];
s q[13];
cx q[14], q[13];
cx q[14], q[13];
sdg q[14];
h q[14];
tdg q[14];
h q[14];
s q[14];
cz q[13], q[14];
sdg q[14];
h q[14];
t q[14];
h q[14];
s q[14];
cx q[14], q[13];
h q[11];
h q[12];
sdg q[11];
cz q[11], q[12];
cx q[12], q[11];
h q[11];
cx q[11], q[12];
cx q[14], q[13];
ccx q[10], q[13], q[164];
cx q[14], q[13];
sdg q[11];
h q[11];
tdg q[11];
h q[11];
s q[11];
cz q[14], q[11];
sdg q[11];
h q[11];
s q[11];
h q[11];
s q[11];
cx q[164], q[11];
sdg q[11];
h q[11];
tdg q[11];
h q[11];
s q[11];
tdg q[11];
sdg q[11];
cx q[164], q[11];
tdg q[11];
z q[11];
sdg q[11];
h q[11];
tdg q[11];
h q[11];
s q[11];
cz q[14], q[11];
sdg q[11];
h q[11];
t q[11];
h q[11];
s q[11];
cx q[14], q[13];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[10], q[13]; }
if (c[4]) { x q[164]; }
cx q[14], q[13];
cx q[11], q[12];
h q[11];
cx q[12], q[11];
cz q[11], q[12];
s q[11];
h q[10];
h q[15];
sdg q[16];
cz q[16], q[17];
cx q[17], q[16];
h q[16];
cx q[16], q[17];
cx q[19], q[18];
ccx q[15], q[18], q[166];
cx q[19], q[18];
sdg q[16];
h q[16];
tdg q[16];
h q[16];
s q[16];
cz q[19], q[16];
sdg q[16];
h q[16];
t q[16];
h q[16];
s q[16];
z q[16];
t q[16];
cx q[166], q[16];
s q[16];
t q[16];
sdg q[16];
h q[16];
t q[16];
h q[16];
s q[16];
cx q[166], q[16];
sdg q[16];
h q[16];
sdg q[16];
h q[16];
s q[16];
cz q[19], q[16];
sdg q[16];
h q[16];
t q[16];
h q[16];
s q[16];
cx q[19], q[18];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[15], q[18]; }
if (c[6]) { x q[166]; }
cx q[19], q[18];
cx q[16], q[17];
h q[16];
cx q[17], q[16];
cz q[16], q[17];
s q[16];
h q[16];
h q[17];
cx q[19], q[18];
sdg q[19];
h q[19];
tdg q[19];
h q[19];
s q[19];
cz q[18], q[19];
sdg q[19];
h q[19];
t q[19];
h q[19];
s q[19];
cx q[19], q[18];
cx q[19], q[18];
sdg q[18];
h q[18];
rz(-0.9553166181245092) q[18];
h q[18];
s q[18];
cx q[19], q[18];
sdg q[18];
h q[18];
rz(-0.9553166181245092) q[18];
h q[18];
s q[18];
s q[19];
cx q[19], q[18];
sdg q[19];
h q[19];
tdg q[19];
h q[19];
s q[19];
cz q[18], q[19];
sdg q[19];
h q[19];
t q[19];
h q[19];
s q[19];
cx q[19], q[18];
x q[16];
x q[17];
x q[15];
ccx q[16], q[17], q[166];
ccx q[166], q[15], q[167];
x q[15];
rz(0.021093750000000043) q[15];
cx q[18], q[19];
rz(-0.18984375000000042) q[19];
cx q[18], q[19];
cx q[15], q[19];
cx q[18], q[19];
rz(0.0632812500000004) q[19];
cx q[18], q[19];
cx q[15], q[19];
rz(0.04218750000000009) q[167];
cx q[18], q[167];
cx q[19], q[167];
rz(0.12656250000000038) q[167];
cx q[19], q[167];
cx q[18], q[167];
x q[15];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[166], q[15]; }
if (c[7]) { x q[167]; }
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[16], q[17]; }
if (c[6]) { x q[166]; }
x q[15];
x q[17];
x q[16];
cx q[19], q[18];
sdg q[19];
h q[19];
tdg q[19];
h q[19];
s q[19];
cz q[18], q[19];
sdg q[19];
h q[19];
t q[19];
h q[19];
s q[19];
cx q[19], q[18];
sdg q[19];
sdg q[18];
h q[18];
rz(0.9553166181245092) q[18];
h q[18];
s q[18];
cx q[19], q[18];
sdg q[18];
h q[18];
rz(0.9553166181245092) q[18];
h q[18];
s q[18];
cx q[19], q[18];
cx q[19], q[18];
sdg q[19];
h q[19];
tdg q[19];
h q[19];
s q[19];
cz q[18], q[19];
sdg q[19];
h q[19];
t q[19];
h q[19];
s q[19];
cx q[19], q[18];
h q[16];
h q[17];
sdg q[16];
cz q[16], q[17];
cx q[17], q[16];
h q[16];
cx q[16], q[17];
cx q[19], q[18];
ccx q[15], q[18], q[166];
cx q[19], q[18];
sdg q[16];
h q[16];
tdg q[16];
h q[16];
s q[16];
cz q[19], q[16];
sdg q[16];
h q[16];
s q[16];
h q[16];
s q[16];
cx q[166], q[16];
sdg q[16];
h q[16];
tdg q[16];
h q[16];
s q[16];
tdg q[16];
sdg q[16];
cx q[166], q[16];
tdg q[16];
z q[16];
sdg q[16];
h q[16];
tdg q[16];
h q[16];
s q[16];
cz q[19], q[16];
sdg q[16];
h q[16];
t q[16];
h q[16];
s q[16];
cx q[19], q[18];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[15], q[18]; }
if (c[6]) { x q[166]; }
cx q[19], q[18];
cx q[16], q[17];
h q[16];
cx q[17], q[16];
cz q[16], q[17];
s q[16];
h q[15];
h q[20];
sdg q[21];
cz q[21], q[22];
cx q[22], q[21];
h q[21];
cx q[21], q[22];
cx q[24], q[23];
ccx q[20], q[23], q[168];
cx q[24], q[23];
sdg q[21];
h q[21];
tdg q[21];
h q[21];
s q[21];
cz q[24], q[21];
sdg q[21];
h q[21];
t q[21];
h q[21];
s q[21];
z q[21];
t q[21];
cx q[168], q[21];
s q[21];
t q[21];
sdg q[21];
h q[21];
t q[21];
h q[21];
s q[21];
cx q[168], q[21];
sdg q[21];
h q[21];
sdg q[21];
h q[21];
s q[21];
cz q[24], q[21];
sdg q[21];
h q[21];
t q[21];
h q[21];
s q[21];
cx q[24], q[23];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[20], q[23]; }
if (c[8]) { x q[168]; }
cx q[24], q[23];
cx q[21], q[22];
h q[21];
cx q[22], q[21];
cz q[21], q[22];
s q[21];
h q[21];
h q[22];
cx q[24], q[23];
sdg q[24];
h q[24];
tdg q[24];
h q[24];
s q[24];
cz q[23], q[24];
sdg q[24];
h q[24];
t q[24];
h q[24];
s q[24];
cx q[24], q[23];
cx q[24], q[23];
sdg q[23];
h q[23];
rz(-0.9553166181245092) q[23];
h q[23];
s q[23];
cx q[24], q[23];
sdg q[23];
h q[23];
rz(-0.9553166181245092) q[23];
h q[23];
s q[23];
s q[24];
cx q[24], q[23];
sdg q[24];
h q[24];
tdg q[24];
h q[24];
s q[24];
cz q[23], q[24];
sdg q[24];
h q[24];
t q[24];
h q[24];
s q[24];
cx q[24], q[23];
x q[21];
x q[22];
x q[20];
ccx q[21], q[22], q[168];
ccx q[168], q[20], q[169];
x q[20];
rz(0.021093750000000043) q[20];
cx q[23], q[24];
rz(-0.18984375000000042) q[24];
cx q[23], q[24];
cx q[20], q[24];
cx q[23], q[24];
rz(0.0632812500000004) q[24];
cx q[23], q[24];
cx q[20], q[24];
rz(0.04218750000000009) q[169];
cx q[23], q[169];
cx q[24], q[169];
rz(0.12656250000000038) q[169];
cx q[24], q[169];
cx q[23], q[169];
x q[20];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[168], q[20]; }
if (c[9]) { x q[169]; }
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[21], q[22]; }
if (c[8]) { x q[168]; }
x q[20];
x q[22];
x q[21];
cx q[24], q[23];
sdg q[24];
h q[24];
tdg q[24];
h q[24];
s q[24];
cz q[23], q[24];
sdg q[24];
h q[24];
t q[24];
h q[24];
s q[24];
cx q[24], q[23];
sdg q[24];
sdg q[23];
h q[23];
rz(0.9553166181245092) q[23];
h q[23];
s q[23];
cx q[24], q[23];
sdg q[23];
h q[23];
rz(0.9553166181245092) q[23];
h q[23];
s q[23];
cx q[24], q[23];
cx q[24], q[23];
sdg q[24];
h q[24];
tdg q[24];
h q[24];
s q[24];
cz q[23], q[24];
sdg q[24];
h q[24];
t q[24];
h q[24];
s q[24];
cx q[24], q[23];
h q[21];
h q[22];
sdg q[21];
cz q[21], q[22];
cx q[22], q[21];
h q[21];
cx q[21], q[22];
cx q[24], q[23];
ccx q[20], q[23], q[168];
cx q[24], q[23];
sdg q[21];
h q[21];
tdg q[21];
h q[21];
s q[21];
cz q[24], q[21];
sdg q[21];
h q[21];
s q[21];
h q[21];
s q[21];
cx q[168], q[21];
sdg q[21];
h q[21];
tdg q[21];
h q[21];
s q[21];
tdg q[21];
sdg q[21];
cx q[168], q[21];
tdg q[21];
z q[21];
sdg q[21];
h q[21];
tdg q[21];
h q[21];
s q[21];
cz q[24], q[21];
sdg q[21];
h q[21];
t q[21];
h q[21];
s q[21];
cx q[24], q[23];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[20], q[23]; }
if (c[8]) { x q[168]; }
cx q[24], q[23];
cx q[21], q[22];
h q[21];
cx q[22], q[21];
cz q[21], q[22];
s q[21];
h q[20];
h q[25];
sdg q[26];
cz q[26], q[27];
cx q[27], q[26];
h q[26];
cx q[26], q[27];
cx q[29], q[28];
ccx q[25], q[28], q[170];
cx q[29], q[28];
sdg q[26];
h q[26];
tdg q[26];
h q[26];
s q[26];
cz q[29], q[26];
sdg q[26];
h q[26];
t q[26];
h q[26];
s q[26];
z q[26];
t q[26];
cx q[170], q[26];
s q[26];
t q[26];
sdg q[26];
h q[26];
t q[26];
h q[26];
s q[26];
cx q[170], q[26];
sdg q[26];
h q[26];
sdg q[26];
h q[26];
s q[26];
cz q[29], q[26];
sdg q[26];
h q[26];
t q[26];
h q[26];
s q[26];
cx q[29], q[28];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[25], q[28]; }
if (c[10]) { x q[170]; }
cx q[29], q[28];
cx q[26], q[27];
h q[26];
cx q[27], q[26];
cz q[26], q[27];
s q[26];
h q[26];
h q[27];
cx q[29], q[28];
sdg q[29];
h q[29];
tdg q[29];
h q[29];
s q[29];
cz q[28], q[29];
sdg q[29];
h q[29];
t q[29];
h q[29];
s q[29];
cx q[29], q[28];
cx q[29], q[28];
sdg q[28];
h q[28];
rz(-0.9553166181245092) q[28];
h q[28];
s q[28];
cx q[29], q[28];
sdg q[28];
h q[28];
rz(-0.9553166181245092) q[28];
h q[28];
s q[28];
s q[29];
cx q[29], q[28];
sdg q[29];
h q[29];
tdg q[29];
h q[29];
s q[29];
cz q[28], q[29];
sdg q[29];
h q[29];
t q[29];
h q[29];
s q[29];
cx q[29], q[28];
x q[26];
x q[27];
x q[25];
ccx q[26], q[27], q[170];
ccx q[170], q[25], q[171];
x q[25];
rz(0.021093750000000043) q[25];
cx q[28], q[29];
rz(-0.18984375000000042) q[29];
cx q[28], q[29];
cx q[25], q[29];
cx q[28], q[29];
rz(0.0632812500000004) q[29];
cx q[28], q[29];
cx q[25], q[29];
rz(0.04218750000000009) q[171];
cx q[28], q[171];
cx q[29], q[171];
rz(0.12656250000000038) q[171];
cx q[29], q[171];
cx q[28], q[171];
x q[25];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[170], q[25]; }
if (c[11]) { x q[171]; }
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[26], q[27]; }
if (c[10]) { x q[170]; }
x q[25];
x q[27];
x q[26];
cx q[29], q[28];
sdg q[29];
h q[29];
tdg q[29];
h q[29];
s q[29];
cz q[28], q[29];
sdg q[29];
h q[29];
t q[29];
h q[29];
s q[29];
cx q[29], q[28];
sdg q[29];
sdg q[28];
h q[28];
rz(0.9553166181245092) q[28];
h q[28];
s q[28];
cx q[29], q[28];
sdg q[28];
h q[28];
rz(0.9553166181245092) q[28];
h q[28];
s q[28];
cx q[29], q[28];
cx q[29], q[28];
sdg q[29];
h q[29];
tdg q[29];
h q[29];
s q[29];
cz q[28], q[29];
sdg q[29];
h q[29];
t q[29];
h q[29];
s q[29];
cx q[29], q[28];
h q[26];
h q[27];
sdg q[26];
cz q[26], q[27];
cx q[27], q[26];
h q[26];
cx q[26], q[27];
cx q[29], q[28];
ccx q[25], q[28], q[170];
cx q[29], q[28];
sdg q[26];
h q[26];
tdg q[26];
h q[26];
s q[26];
cz q[29], q[26];
sdg q[26];
h q[26];
s q[26];
h q[26];
s q[26];
cx q[170], q[26];
sdg q[26];
h q[26];
tdg q[26];
h q[26];
s q[26];
tdg q[26];
sdg q[26];
cx q[170], q[26];
tdg q[26];
z q[26];
sdg q[26];
h q[26];
tdg q[26];
h q[26];
s q[26];
cz q[29], q[26];
sdg q[26];
h q[26];
t q[26];
h q[26];
s q[26];
cx q[29], q[28];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[25], q[28]; }
if (c[10]) { x q[170]; }
cx q[29], q[28];
cx q[26], q[27];
h q[26];
cx q[27], q[26];
cz q[26], q[27];
s q[26];
h q[25];
h q[30];
sdg q[31];
cz q[31], q[32];
cx q[32], q[31];
h q[31];
cx q[31], q[32];
cx q[34], q[33];
ccx q[30], q[33], q[172];
cx q[34], q[33];
sdg q[31];
h q[31];
tdg q[31];
h q[31];
s q[31];
cz q[34], q[31];
sdg q[31];
h q[31];
t q[31];
h q[31];
s q[31];
z q[31];
t q[31];
cx q[172], q[31];
s q[31];
t q[31];
sdg q[31];
h q[31];
t q[31];
h q[31];
s q[31];
cx q[172], q[31];
sdg q[31];
h q[31];
sdg q[31];
h q[31];
s q[31];
cz q[34], q[31];
sdg q[31];
h q[31];
t q[31];
h q[31];
s q[31];
cx q[34], q[33];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[30], q[33]; }
if (c[12]) { x q[172]; }
cx q[34], q[33];
cx q[31], q[32];
h q[31];
cx q[32], q[31];
cz q[31], q[32];
s q[31];
h q[31];
h q[32];
cx q[34], q[33];
sdg q[34];
h q[34];
tdg q[34];
h q[34];
s q[34];
cz q[33], q[34];
sdg q[34];
h q[34];
t q[34];
h q[34];
s q[34];
cx q[34], q[33];
cx q[34], q[33];
sdg q[33];
h q[33];
rz(-0.9553166181245092) q[33];
h q[33];
s q[33];
cx q[34], q[33];
sdg q[33];
h q[33];
rz(-0.9553166181245092) q[33];
h q[33];
s q[33];
s q[34];
cx q[34], q[33];
sdg q[34];
h q[34];
tdg q[34];
h q[34];
s q[34];
cz q[33], q[34];
sdg q[34];
h q[34];
t q[34];
h q[34];
s q[34];
cx q[34], q[33];
x q[31];
x q[32];
x q[30];
ccx q[31], q[32], q[172];
ccx q[172], q[30], q[173];
x q[30];
rz(0.021093750000000043) q[30];
cx q[33], q[34];
rz(-0.18984375000000042) q[34];
cx q[33], q[34];
cx q[30], q[34];
cx q[33], q[34];
rz(0.0632812500000004) q[34];
cx q[33], q[34];
cx q[30], q[34];
rz(0.04218750000000009) q[173];
cx q[33], q[173];
cx q[34], q[173];
rz(0.12656250000000038) q[173];
cx q[34], q[173];
cx q[33], q[173];
x q[30];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[172], q[30]; }
if (c[13]) { x q[173]; }
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[31], q[32]; }
if (c[12]) { x q[172]; }
x q[30];
x q[32];
x q[31];
cx q[34], q[33];
sdg q[34];
h q[34];
tdg q[34];
h q[34];
s q[34];
cz q[33], q[34];
sdg q[34];
h q[34];
t q[34];
h q[34];
s q[34];
cx q[34], q[33];
sdg q[34];
sdg q[33];
h q[33];
rz(0.9553166181245092) q[33];
h q[33];
s q[33];
cx q[34], q[33];
sdg q[33];
h q[33];
rz(0.9553166181245092) q[33];
h q[33];
s q[33];
cx q[34], q[33];
cx q[34], q[33];
sdg q[34];
h q[34];
tdg q[34];
h q[34];
s q[34];
cz q[33], q[34];
sdg q[34];
h q[34];
t q[34];
h q[34];
s q[34];
cx q[34], q[33];
h q[31];
h q[32];
sdg q[31];
cz q[31], q[32];
cx q[32], q[31];
h q[31];
cx q[31], q[32];
cx q[34], q[33];
ccx q[30], q[33], q[172];
cx q[34], q[33];
sdg q[31];
h q[31];
tdg q[31];
h q[31];
s q[31];
cz q[34], q[31];
sdg q[31];
h q[31];
s q[31];
h q[31];
s q[31];
cx q[172], q[31];
sdg q[31];
h q[31];
tdg q[31];
h q[31];
s q[31];
tdg q[31];
sdg q[31];
cx q[172], q[31];
tdg q[31];
z q[31];
sdg q[31];
h q[31];
tdg q[31];
h q[31];
s q[31];
cz q[34], q[31];
sdg q[31];
h q[31];
t q[31];
h q[31];
s q[31];
cx q[34], q[33];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[30], q[33]; }
if (c[12]) { x q[172]; }
cx q[34], q[33];
cx q[31], q[32];
h q[31];
cx q[32], q[31];
cz q[31], q[32];
s q[31];
h q[30];
h q[35];
sdg q[36];
cz q[36], q[37];
cx q[37], q[36];
h q[36];
cx q[36], q[37];
cx q[39], q[38];
ccx q[35], q[38], q[174];
cx q[39], q[38];
sdg q[36];
h q[36];
tdg q[36];
h q[36];
s q[36];
cz q[39], q[36];
sdg q[36];
h q[36];
t q[36];
h q[36];
s q[36];
z q[36];
t q[36];
cx q[174], q[36];
s q[36];
t q[36];
sdg q[36];
h q[36];
t q[36];
h q[36];
s q[36];
cx q[174], q[36];
sdg q[36];
h q[36];
sdg q[36];
h q[36];
s q[36];
cz q[39], q[36];
sdg q[36];
h q[36];
t q[36];
h q[36];
s q[36];
cx q[39], q[38];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[35], q[38]; }
if (c[14]) { x q[174]; }
cx q[39], q[38];
cx q[36], q[37];
h q[36];
cx q[37], q[36];
cz q[36], q[37];
s q[36];
h q[36];
h q[37];
cx q[39], q[38];
sdg q[39];
h q[39];
tdg q[39];
h q[39];
s q[39];
cz q[38], q[39];
sdg q[39];
h q[39];
t q[39];
h q[39];
s q[39];
cx q[39], q[38];
cx q[39], q[38];
sdg q[38];
h q[38];
rz(-0.9553166181245092) q[38];
h q[38];
s q[38];
cx q[39], q[38];
sdg q[38];
h q[38];
rz(-0.9553166181245092) q[38];
h q[38];
s q[38];
s q[39];
cx q[39], q[38];
sdg q[39];
h q[39];
tdg q[39];
h q[39];
s q[39];
cz q[38], q[39];
sdg q[39];
h q[39];
t q[39];
h q[39];
s q[39];
cx q[39], q[38];
x q[36];
x q[37];
x q[35];
ccx q[36], q[37], q[174];
ccx q[174], q[35], q[175];
x q[35];
rz(0.021093750000000043) q[35];
cx q[38], q[39];
rz(-0.18984375000000042) q[39];
cx q[38], q[39];
cx q[35], q[39];
cx q[38], q[39];
rz(0.0632812500000004) q[39];
cx q[38], q[39];
cx q[35], q[39];
rz(0.04218750000000009) q[175];
cx q[38], q[175];
cx q[39], q[175];
rz(0.12656250000000038) q[175];
cx q[39], q[175];
cx q[38], q[175];
x q[35];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[174], q[35]; }
if (c[15]) { x q[175]; }
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[36], q[37]; }
if (c[14]) { x q[174]; }
x q[35];
x q[37];
x q[36];
cx q[39], q[38];
sdg q[39];
h q[39];
tdg q[39];
h q[39];
s q[39];
cz q[38], q[39];
sdg q[39];
h q[39];
t q[39];
h q[39];
s q[39];
cx q[39], q[38];
sdg q[39];
sdg q[38];
h q[38];
rz(0.9553166181245092) q[38];
h q[38];
s q[38];
cx q[39], q[38];
sdg q[38];
h q[38];
rz(0.9553166181245092) q[38];
h q[38];
s q[38];
cx q[39], q[38];
cx q[39], q[38];
sdg q[39];
h q[39];
tdg q[39];
h q[39];
s q[39];
cz q[38], q[39];
sdg q[39];
h q[39];
t q[39];
h q[39];
s q[39];
cx q[39], q[38];
h q[36];
h q[37];
sdg q[36];
cz q[36], q[37];
cx q[37], q[36];
h q[36];
cx q[36], q[37];
cx q[39], q[38];
ccx q[35], q[38], q[174];
cx q[39], q[38];
sdg q[36];
h q[36];
tdg q[36];
h q[36];
s q[36];
cz q[39], q[36];
sdg q[36];
h q[36];
s q[36];
h q[36];
s q[36];
cx q[174], q[36];
sdg q[36];
h q[36];
tdg q[36];
h q[36];
s q[36];
tdg q[36];
sdg q[36];
cx q[174], q[36];
tdg q[36];
z q[36];
sdg q[36];
h q[36];
tdg q[36];
h q[36];
s q[36];
cz q[39], q[36];
sdg q[36];
h q[36];
t q[36];
h q[36];
s q[36];
cx q[39], q[38];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[35], q[38]; }
if (c[14]) { x q[174]; }
cx q[39], q[38];
cx q[36], q[37];
h q[36];
cx q[37], q[36];
cz q[36], q[37];
s q[36];
h q[35];
h q[40];
sdg q[41];
cz q[41], q[42];
cx q[42], q[41];
h q[41];
cx q[41], q[42];
cx q[44], q[43];
ccx q[40], q[43], q[160];
cx q[44], q[43];
sdg q[41];
h q[41];
tdg q[41];
h q[41];
s q[41];
cz q[44], q[41];
sdg q[41];
h q[41];
t q[41];
h q[41];
s q[41];
z q[41];
t q[41];
cx q[160], q[41];
s q[41];
t q[41];
sdg q[41];
h q[41];
t q[41];
h q[41];
s q[41];
cx q[160], q[41];
sdg q[41];
h q[41];
sdg q[41];
h q[41];
s q[41];
cz q[44], q[41];
sdg q[41];
h q[41];
t q[41];
h q[41];
s q[41];
cx q[44], q[43];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[40], q[43]; }
if (c[0]) { x q[160]; }
cx q[44], q[43];
cx q[41], q[42];
h q[41];
cx q[42], q[41];
cz q[41], q[42];
s q[41];
h q[41];
h q[42];
cx q[44], q[43];
sdg q[44];
h q[44];
tdg q[44];
h q[44];
s q[44];
cz q[43], q[44];
sdg q[44];
h q[44];
t q[44];
h q[44];
s q[44];
cx q[44], q[43];
cx q[44], q[43];
sdg q[43];
h q[43];
rz(-0.9553166181245092) q[43];
h q[43];
s q[43];
cx q[44], q[43];
sdg q[43];
h q[43];
rz(-0.9553166181245092) q[43];
h q[43];
s q[43];
s q[44];
cx q[44], q[43];
sdg q[44];
h q[44];
tdg q[44];
h q[44];
s q[44];
cz q[43], q[44];
sdg q[44];
h q[44];
t q[44];
h q[44];
s q[44];
cx q[44], q[43];
x q[41];
x q[42];
x q[40];
ccx q[41], q[42], q[160];
ccx q[160], q[40], q[161];
x q[40];
rz(0.021093750000000043) q[40];
cx q[43], q[44];
rz(-0.18984375000000042) q[44];
cx q[43], q[44];
cx q[40], q[44];
cx q[43], q[44];
rz(0.0632812500000004) q[44];
cx q[43], q[44];
cx q[40], q[44];
rz(0.04218750000000009) q[161];
cx q[43], q[161];
cx q[44], q[161];
rz(0.12656250000000038) q[161];
cx q[44], q[161];
cx q[43], q[161];
x q[40];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[160], q[40]; }
if (c[1]) { x q[161]; }
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[41], q[42]; }
if (c[0]) { x q[160]; }
x q[40];
x q[42];
x q[41];
cx q[44], q[43];
sdg q[44];
h q[44];
tdg q[44];
h q[44];
s q[44];
cz q[43], q[44];
sdg q[44];
h q[44];
t q[44];
h q[44];
s q[44];
cx q[44], q[43];
sdg q[44];
sdg q[43];
h q[43];
rz(0.9553166181245092) q[43];
h q[43];
s q[43];
cx q[44], q[43];
sdg q[43];
h q[43];
rz(0.9553166181245092) q[43];
h q[43];
s q[43];
cx q[44], q[43];
cx q[44], q[43];
sdg q[44];
h q[44];
tdg q[44];
h q[44];
s q[44];
cz q[43], q[44];
sdg q[44];
h q[44];
t q[44];
h q[44];
s q[44];
cx q[44], q[43];
h q[41];
h q[42];
sdg q[41];
cz q[41], q[42];
cx q[42], q[41];
h q[41];
cx q[41], q[42];
cx q[44], q[43];
ccx q[40], q[43], q[160];
cx q[44], q[43];
sdg q[41];
h q[41];
tdg q[41];
h q[41];
s q[41];
cz q[44], q[41];
sdg q[41];
h q[41];
s q[41];
h q[41];
s q[41];
cx q[160], q[41];
sdg q[41];
h q[41];
tdg q[41];
h q[41];
s q[41];
tdg q[41];
sdg q[41];
cx q[160], q[41];
tdg q[41];
z q[41];
sdg q[41];
h q[41];
tdg q[41];
h q[41];
s q[41];
cz q[44], q[41];
sdg q[41];
h q[41];
t q[41];
h q[41];
s q[41];
cx q[44], q[43];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[40], q[43]; }
if (c[0]) { x q[160]; }
cx q[44], q[43];
cx q[41], q[42];
h q[41];
cx q[42], q[41];
cz q[41], q[42];
s q[41];
h q[40];
h q[45];
sdg q[46];
cz q[46], q[47];
cx q[47], q[46];
h q[46];
cx q[46], q[47];
cx q[49], q[48];
ccx q[45], q[48], q[162];
cx q[49], q[48];
sdg q[46];
h q[46];
tdg q[46];
h q[46];
s q[46];
cz q[49], q[46];
sdg q[46];
h q[46];
t q[46];
h q[46];
s q[46];
z q[46];
t q[46];
cx q[162], q[46];
s q[46];
t q[46];
sdg q[46];
h q[46];
t q[46];
h q[46];
s q[46];
cx q[162], q[46];
sdg q[46];
h q[46];
sdg q[46];
h q[46];
s q[46];
cz q[49], q[46];
sdg q[46];
h q[46];
t q[46];
h q[46];
s q[46];
cx q[49], q[48];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[45], q[48]; }
if (c[2]) { x q[162]; }
cx q[49], q[48];
cx q[46], q[47];
h q[46];
cx q[47], q[46];
cz q[46], q[47];
s q[46];
h q[46];
h q[47];
cx q[49], q[48];
sdg q[49];
h q[49];
tdg q[49];
h q[49];
s q[49];
cz q[48], q[49];
sdg q[49];
h q[49];
t q[49];
h q[49];
s q[49];
cx q[49], q[48];
cx q[49], q[48];
sdg q[48];
h q[48];
rz(-0.9553166181245092) q[48];
h q[48];
s q[48];
cx q[49], q[48];
sdg q[48];
h q[48];
rz(-0.9553166181245092) q[48];
h q[48];
s q[48];
s q[49];
cx q[49], q[48];
sdg q[49];
h q[49];
tdg q[49];
h q[49];
s q[49];
cz q[48], q[49];
sdg q[49];
h q[49];
t q[49];
h q[49];
s q[49];
cx q[49], q[48];
x q[46];
x q[47];
x q[45];
ccx q[46], q[47], q[162];
ccx q[162], q[45], q[163];
x q[45];
rz(0.021093750000000043) q[45];
cx q[48], q[49];
rz(-0.18984375000000042) q[49];
cx q[48], q[49];
cx q[45], q[49];
cx q[48], q[49];
rz(0.0632812500000004) q[49];
cx q[48], q[49];
cx q[45], q[49];
rz(0.04218750000000009) q[163];
cx q[48], q[163];
cx q[49], q[163];
rz(0.12656250000000038) q[163];
cx q[49], q[163];
cx q[48], q[163];
x q[45];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[162], q[45]; }
if (c[3]) { x q[163]; }
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[46], q[47]; }
if (c[2]) { x q[162]; }
x q[45];
x q[47];
x q[46];
cx q[49], q[48];
sdg q[49];
h q[49];
tdg q[49];
h q[49];
s q[49];
cz q[48], q[49];
sdg q[49];
h q[49];
t q[49];
h q[49];
s q[49];
cx q[49], q[48];
sdg q[49];
sdg q[48];
h q[48];
rz(0.9553166181245092) q[48];
h q[48];
s q[48];
cx q[49], q[48];
sdg q[48];
h q[48];
rz(0.9553166181245092) q[48];
h q[48];
s q[48];
cx q[49], q[48];
cx q[49], q[48];
sdg q[49];
h q[49];
tdg q[49];
h q[49];
s q[49];
cz q[48], q[49];
sdg q[49];
h q[49];
t q[49];
h q[49];
s q[49];
cx q[49], q[48];
h q[46];
h q[47];
sdg q[46];
cz q[46], q[47];
cx q[47], q[46];
h q[46];
cx q[46], q[47];
cx q[49], q[48];
ccx q[45], q[48], q[162];
cx q[49], q[48];
sdg q[46];
h q[46];
tdg q[46];
h q[46];
s q[46];
cz q[49], q[46];
sdg q[46];
h q[46];
s q[46];
h q[46];
s q[46];
cx q[162], q[46];
sdg q[46];
h q[46];
tdg q[46];
h q[46];
s q[46];
tdg q[46];
sdg q[46];
cx q[162], q[46];
tdg q[46];
z q[46];
sdg q[46];
h q[46];
tdg q[46];
h q[46];
s q[46];
cz q[49], q[46];
sdg q[46];
h q[46];
t q[46];
h q[46];
s q[46];
cx q[49], q[48];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[45], q[48]; }
if (c[2]) { x q[162]; }
cx q[49], q[48];
cx q[46], q[47];
h q[46];
cx q[47], q[46];
cz q[46], q[47];
s q[46];
h q[45];
h q[50];
sdg q[51];
cz q[51], q[52];
cx q[52], q[51];
h q[51];
cx q[51], q[52];
cx q[54], q[53];
ccx q[50], q[53], q[164];
cx q[54], q[53];
sdg q[51];
h q[51];
tdg q[51];
h q[51];
s q[51];
cz q[54], q[51];
sdg q[51];
h q[51];
t q[51];
h q[51];
s q[51];
z q[51];
t q[51];
cx q[164], q[51];
s q[51];
t q[51];
sdg q[51];
h q[51];
t q[51];
h q[51];
s q[51];
cx q[164], q[51];
sdg q[51];
h q[51];
sdg q[51];
h q[51];
s q[51];
cz q[54], q[51];
sdg q[51];
h q[51];
t q[51];
h q[51];
s q[51];
cx q[54], q[53];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[50], q[53]; }
if (c[4]) { x q[164]; }
cx q[54], q[53];
cx q[51], q[52];
h q[51];
cx q[52], q[51];
cz q[51], q[52];
s q[51];
h q[51];
h q[52];
cx q[54], q[53];
sdg q[54];
h q[54];
tdg q[54];
h q[54];
s q[54];
cz q[53], q[54];
sdg q[54];
h q[54];
t q[54];
h q[54];
s q[54];
cx q[54], q[53];
cx q[54], q[53];
sdg q[53];
h q[53];
rz(-0.9553166181245092) q[53];
h q[53];
s q[53];
cx q[54], q[53];
sdg q[53];
h q[53];
rz(-0.9553166181245092) q[53];
h q[53];
s q[53];
s q[54];
cx q[54], q[53];
sdg q[54];
h q[54];
tdg q[54];
h q[54];
s q[54];
cz q[53], q[54];
sdg q[54];
h q[54];
t q[54];
h q[54];
s q[54];
cx q[54], q[53];
x q[51];
x q[52];
x q[50];
ccx q[51], q[52], q[164];
ccx q[164], q[50], q[165];
x q[50];
rz(0.021093750000000043) q[50];
cx q[53], q[54];
rz(-0.18984375000000042) q[54];
cx q[53], q[54];
cx q[50], q[54];
cx q[53], q[54];
rz(0.0632812500000004) q[54];
cx q[53], q[54];
cx q[50], q[54];
rz(0.04218750000000009) q[165];
cx q[53], q[165];
cx q[54], q[165];
rz(0.12656250000000038) q[165];
cx q[54], q[165];
cx q[53], q[165];
x q[50];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[164], q[50]; }
if (c[5]) { x q[165]; }
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[51], q[52]; }
if (c[4]) { x q[164]; }
x q[50];
x q[52];
x q[51];
cx q[54], q[53];
sdg q[54];
h q[54];
tdg q[54];
h q[54];
s q[54];
cz q[53], q[54];
sdg q[54];
h q[54];
t q[54];
h q[54];
s q[54];
cx q[54], q[53];
sdg q[54];
sdg q[53];
h q[53];
rz(0.9553166181245092) q[53];
h q[53];
s q[53];
cx q[54], q[53];
sdg q[53];
h q[53];
rz(0.9553166181245092) q[53];
h q[53];
s q[53];
cx q[54], q[53];
cx q[54], q[53];
sdg q[54];
h q[54];
tdg q[54];
h q[54];
s q[54];
cz q[53], q[54];
sdg q[54];
h q[54];
t q[54];
h q[54];
s q[54];
cx q[54], q[53];
h q[51];
h q[52];
sdg q[51];
cz q[51], q[52];
cx q[52], q[51];
h q[51];
cx q[51], q[52];
cx q[54], q[53];
ccx q[50], q[53], q[164];
cx q[54], q[53];
sdg q[51];
h q[51];
tdg q[51];
h q[51];
s q[51];
cz q[54], q[51];
sdg q[51];
h q[51];
s q[51];
h q[51];
s q[51];
cx q[164], q[51];
sdg q[51];
h q[51];
tdg q[51];
h q[51];
s q[51];
tdg q[51];
sdg q[51];
cx q[164], q[51];
tdg q[51];
z q[51];
sdg q[51];
h q[51];
tdg q[51];
h q[51];
s q[51];
cz q[54], q[51];
sdg q[51];
h q[51];
t q[51];
h q[51];
s q[51];
cx q[54], q[53];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[50], q[53]; }
if (c[4]) { x q[164]; }
cx q[54], q[53];
cx q[51], q[52];
h q[51];
cx q[52], q[51];
cz q[51], q[52];
s q[51];
h q[50];
h q[55];
sdg q[56];
cz q[56], q[57];
cx q[57], q[56];
h q[56];
cx q[56], q[57];
cx q[59], q[58];
ccx q[55], q[58], q[166];
cx q[59], q[58];
sdg q[56];
h q[56];
tdg q[56];
h q[56];
s q[56];
cz q[59], q[56];
sdg q[56];
h q[56];
t q[56];
h q[56];
s q[56];
z q[56];
t q[56];
cx q[166], q[56];
s q[56];
t q[56];
sdg q[56];
h q[56];
t q[56];
h q[56];
s q[56];
cx q[166], q[56];
sdg q[56];
h q[56];
sdg q[56];
h q[56];
s q[56];
cz q[59], q[56];
sdg q[56];
h q[56];
t q[56];
h q[56];
s q[56];
cx q[59], q[58];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[55], q[58]; }
if (c[6]) { x q[166]; }
cx q[59], q[58];
cx q[56], q[57];
h q[56];
cx q[57], q[56];
cz q[56], q[57];
s q[56];
h q[56];
h q[57];
cx q[59], q[58];
sdg q[59];
h q[59];
tdg q[59];
h q[59];
s q[59];
cz q[58], q[59];
sdg q[59];
h q[59];
t q[59];
h q[59];
s q[59];
cx q[59], q[58];
cx q[59], q[58];
sdg q[58];
h q[58];
rz(-0.9553166181245092) q[58];
h q[58];
s q[58];
cx q[59], q[58];
sdg q[58];
h q[58];
rz(-0.9553166181245092) q[58];
h q[58];
s q[58];
s q[59];
cx q[59], q[58];
sdg q[59];
h q[59];
tdg q[59];
h q[59];
s q[59];
cz q[58], q[59];
sdg q[59];
h q[59];
t q[59];
h q[59];
s q[59];
cx q[59], q[58];
x q[56];
x q[57];
x q[55];
ccx q[56], q[57], q[166];
ccx q[166], q[55], q[167];
x q[55];
rz(0.021093750000000043) q[55];
cx q[58], q[59];
rz(-0.18984375000000042) q[59];
cx q[58], q[59];
cx q[55], q[59];
cx q[58], q[59];
rz(0.0632812500000004) q[59];
cx q[58], q[59];
cx q[55], q[59];
rz(0.04218750000000009) q[167];
cx q[58], q[167];
cx q[59], q[167];
rz(0.12656250000000038) q[167];
cx q[59], q[167];
cx q[58], q[167];
x q[55];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[166], q[55]; }
if (c[7]) { x q[167]; }
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[56], q[57]; }
if (c[6]) { x q[166]; }
x q[55];
x q[57];
x q[56];
cx q[59], q[58];
sdg q[59];
h q[59];
tdg q[59];
h q[59];
s q[59];
cz q[58], q[59];
sdg q[59];
h q[59];
t q[59];
h q[59];
s q[59];
cx q[59], q[58];
sdg q[59];
sdg q[58];
h q[58];
rz(0.9553166181245092) q[58];
h q[58];
s q[58];
cx q[59], q[58];
sdg q[58];
h q[58];
rz(0.9553166181245092) q[58];
h q[58];
s q[58];
cx q[59], q[58];
cx q[59], q[58];
sdg q[59];
h q[59];
tdg q[59];
h q[59];
s q[59];
cz q[58], q[59];
sdg q[59];
h q[59];
t q[59];
h q[59];
s q[59];
cx q[59], q[58];
h q[56];
h q[57];
sdg q[56];
cz q[56], q[57];
cx q[57], q[56];
h q[56];
cx q[56], q[57];
cx q[59], q[58];
ccx q[55], q[58], q[166];
cx q[59], q[58];
sdg q[56];
h q[56];
tdg q[56];
h q[56];
s q[56];
cz q[59], q[56];
sdg q[56];
h q[56];
s q[56];
h q[56];
s q[56];
cx q[166], q[56];
sdg q[56];
h q[56];
tdg q[56];
h q[56];
s q[56];
tdg q[56];
sdg q[56];
cx q[166], q[56];
tdg q[56];
z q[56];
sdg q[56];
h q[56];
tdg q[56];
h q[56];
s q[56];
cz q[59], q[56];
sdg q[56];
h q[56];
t q[56];
h q[56];
s q[56];
cx q[59], q[58];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[55], q[58]; }
if (c[6]) { x q[166]; }
cx q[59], q[58];
cx q[56], q[57];
h q[56];
cx q[57], q[56];
cz q[56], q[57];
s q[56];
h q[55];
h q[60];
sdg q[61];
cz q[61], q[62];
cx q[62], q[61];
h q[61];
cx q[61], q[62];
cx q[64], q[63];
ccx q[60], q[63], q[168];
cx q[64], q[63];
sdg q[61];
h q[61];
tdg q[61];
h q[61];
s q[61];
cz q[64], q[61];
sdg q[61];
h q[61];
t q[61];
h q[61];
s q[61];
z q[61];
t q[61];
cx q[168], q[61];
s q[61];
t q[61];
sdg q[61];
h q[61];
t q[61];
h q[61];
s q[61];
cx q[168], q[61];
sdg q[61];
h q[61];
sdg q[61];
h q[61];
s q[61];
cz q[64], q[61];
sdg q[61];
h q[61];
t q[61];
h q[61];
s q[61];
cx q[64], q[63];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[60], q[63]; }
if (c[8]) { x q[168]; }
cx q[64], q[63];
cx q[61], q[62];
h q[61];
cx q[62], q[61];
cz q[61], q[62];
s q[61];
h q[61];
h q[62];
cx q[64], q[63];
sdg q[64];
h q[64];
tdg q[64];
h q[64];
s q[64];
cz q[63], q[64];
sdg q[64];
h q[64];
t q[64];
h q[64];
s q[64];
cx q[64], q[63];
cx q[64], q[63];
sdg q[63];
h q[63];
rz(-0.9553166181245092) q[63];
h q[63];
s q[63];
cx q[64], q[63];
sdg q[63];
h q[63];
rz(-0.9553166181245092) q[63];
h q[63];
s q[63];
s q[64];
cx q[64], q[63];
sdg q[64];
h q[64];
tdg q[64];
h q[64];
s q[64];
cz q[63], q[64];
sdg q[64];
h q[64];
t q[64];
h q[64];
s q[64];
cx q[64], q[63];
x q[61];
x q[62];
x q[60];
ccx q[61], q[62], q[168];
ccx q[168], q[60], q[169];
x q[60];
rz(0.021093750000000043) q[60];
cx q[63], q[64];
rz(-0.18984375000000042) q[64];
cx q[63], q[64];
cx q[60], q[64];
cx q[63], q[64];
rz(0.0632812500000004) q[64];
cx q[63], q[64];
cx q[60], q[64];
rz(0.04218750000000009) q[169];
cx q[63], q[169];
cx q[64], q[169];
rz(0.12656250000000038) q[169];
cx q[64], q[169];
cx q[63], q[169];
x q[60];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[168], q[60]; }
if (c[9]) { x q[169]; }
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[61], q[62]; }
if (c[8]) { x q[168]; }
x q[60];
x q[62];
x q[61];
cx q[64], q[63];
sdg q[64];
h q[64];
tdg q[64];
h q[64];
s q[64];
cz q[63], q[64];
sdg q[64];
h q[64];
t q[64];
h q[64];
s q[64];
cx q[64], q[63];
sdg q[64];
sdg q[63];
h q[63];
rz(0.9553166181245092) q[63];
h q[63];
s q[63];
cx q[64], q[63];
sdg q[63];
h q[63];
rz(0.9553166181245092) q[63];
h q[63];
s q[63];
cx q[64], q[63];
cx q[64], q[63];
sdg q[64];
h q[64];
tdg q[64];
h q[64];
s q[64];
cz q[63], q[64];
sdg q[64];
h q[64];
t q[64];
h q[64];
s q[64];
cx q[64], q[63];
h q[61];
h q[62];
sdg q[61];
cz q[61], q[62];
cx q[62], q[61];
h q[61];
cx q[61], q[62];
cx q[64], q[63];
ccx q[60], q[63], q[168];
cx q[64], q[63];
sdg q[61];
h q[61];
tdg q[61];
h q[61];
s q[61];
cz q[64], q[61];
sdg q[61];
h q[61];
s q[61];
h q[61];
s q[61];
cx q[168], q[61];
sdg q[61];
h q[61];
tdg q[61];
h q[61];
s q[61];
tdg q[61];
sdg q[61];
cx q[168], q[61];
tdg q[61];
z q[61];
sdg q[61];
h q[61];
tdg q[61];
h q[61];
s q[61];
cz q[64], q[61];
sdg q[61];
h q[61];
t q[61];
h q[61];
s q[61];
cx q[64], q[63];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[60], q[63]; }
if (c[8]) { x q[168]; }
cx q[64], q[63];
cx q[61], q[62];
h q[61];
cx q[62], q[61];
cz q[61], q[62];
s q[61];
h q[60];
h q[65];
sdg q[66];
cz q[66], q[67];
cx q[67], q[66];
h q[66];
cx q[66], q[67];
cx q[69], q[68];
ccx q[65], q[68], q[170];
cx q[69], q[68];
sdg q[66];
h q[66];
tdg q[66];
h q[66];
s q[66];
cz q[69], q[66];
sdg q[66];
h q[66];
t q[66];
h q[66];
s q[66];
z q[66];
t q[66];
cx q[170], q[66];
s q[66];
t q[66];
sdg q[66];
h q[66];
t q[66];
h q[66];
s q[66];
cx q[170], q[66];
sdg q[66];
h q[66];
sdg q[66];
h q[66];
s q[66];
cz q[69], q[66];
sdg q[66];
h q[66];
t q[66];
h q[66];
s q[66];
cx q[69], q[68];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[65], q[68]; }
if (c[10]) { x q[170]; }
cx q[69], q[68];
cx q[66], q[67];
h q[66];
cx q[67], q[66];
cz q[66], q[67];
s q[66];
h q[66];
h q[67];
cx q[69], q[68];
sdg q[69];
h q[69];
tdg q[69];
h q[69];
s q[69];
cz q[68], q[69];
sdg q[69];
h q[69];
t q[69];
h q[69];
s q[69];
cx q[69], q[68];
cx q[69], q[68];
sdg q[68];
h q[68];
rz(-0.9553166181245092) q[68];
h q[68];
s q[68];
cx q[69], q[68];
sdg q[68];
h q[68];
rz(-0.9553166181245092) q[68];
h q[68];
s q[68];
s q[69];
cx q[69], q[68];
sdg q[69];
h q[69];
tdg q[69];
h q[69];
s q[69];
cz q[68], q[69];
sdg q[69];
h q[69];
t q[69];
h q[69];
s q[69];
cx q[69], q[68];
x q[66];
x q[67];
x q[65];
ccx q[66], q[67], q[170];
ccx q[170], q[65], q[171];
x q[65];
rz(0.021093750000000043) q[65];
cx q[68], q[69];
rz(-0.18984375000000042) q[69];
cx q[68], q[69];
cx q[65], q[69];
cx q[68], q[69];
rz(0.0632812500000004) q[69];
cx q[68], q[69];
cx q[65], q[69];
rz(0.04218750000000009) q[171];
cx q[68], q[171];
cx q[69], q[171];
rz(0.12656250000000038) q[171];
cx q[69], q[171];
cx q[68], q[171];
x q[65];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[170], q[65]; }
if (c[11]) { x q[171]; }
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[66], q[67]; }
if (c[10]) { x q[170]; }
x q[65];
x q[67];
x q[66];
cx q[69], q[68];
sdg q[69];
h q[69];
tdg q[69];
h q[69];
s q[69];
cz q[68], q[69];
sdg q[69];
h q[69];
t q[69];
h q[69];
s q[69];
cx q[69], q[68];
sdg q[69];
sdg q[68];
h q[68];
rz(0.9553166181245092) q[68];
h q[68];
s q[68];
cx q[69], q[68];
sdg q[68];
h q[68];
rz(0.9553166181245092) q[68];
h q[68];
s q[68];
cx q[69], q[68];
cx q[69], q[68];
sdg q[69];
h q[69];
tdg q[69];
h q[69];
s q[69];
cz q[68], q[69];
sdg q[69];
h q[69];
t q[69];
h q[69];
s q[69];
cx q[69], q[68];
h q[66];
h q[67];
sdg q[66];
cz q[66], q[67];
cx q[67], q[66];
h q[66];
cx q[66], q[67];
cx q[69], q[68];
ccx q[65], q[68], q[170];
cx q[69], q[68];
sdg q[66];
h q[66];
tdg q[66];
h q[66];
s q[66];
cz q[69], q[66];
sdg q[66];
h q[66];
s q[66];
h q[66];
s q[66];
cx q[170], q[66];
sdg q[66];
h q[66];
tdg q[66];
h q[66];
s q[66];
tdg q[66];
sdg q[66];
cx q[170], q[66];
tdg q[66];
z q[66];
sdg q[66];
h q[66];
tdg q[66];
h q[66];
s q[66];
cz q[69], q[66];
sdg q[66];
h q[66];
t q[66];
h q[66];
s q[66];
cx q[69], q[68];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[65], q[68]; }
if (c[10]) { x q[170]; }
cx q[69], q[68];
cx q[66], q[67];
h q[66];
cx q[67], q[66];
cz q[66], q[67];
s q[66];
h q[65];
h q[70];
sdg q[71];
cz q[71], q[72];
cx q[72], q[71];
h q[71];
cx q[71], q[72];
cx q[74], q[73];
ccx q[70], q[73], q[172];
cx q[74], q[73];
sdg q[71];
h q[71];
tdg q[71];
h q[71];
s q[71];
cz q[74], q[71];
sdg q[71];
h q[71];
t q[71];
h q[71];
s q[71];
z q[71];
t q[71];
cx q[172], q[71];
s q[71];
t q[71];
sdg q[71];
h q[71];
t q[71];
h q[71];
s q[71];
cx q[172], q[71];
sdg q[71];
h q[71];
sdg q[71];
h q[71];
s q[71];
cz q[74], q[71];
sdg q[71];
h q[71];
t q[71];
h q[71];
s q[71];
cx q[74], q[73];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[70], q[73]; }
if (c[12]) { x q[172]; }
cx q[74], q[73];
cx q[71], q[72];
h q[71];
cx q[72], q[71];
cz q[71], q[72];
s q[71];
h q[71];
h q[72];
cx q[74], q[73];
sdg q[74];
h q[74];
tdg q[74];
h q[74];
s q[74];
cz q[73], q[74];
sdg q[74];
h q[74];
t q[74];
h q[74];
s q[74];
cx q[74], q[73];
cx q[74], q[73];
sdg q[73];
h q[73];
rz(-0.9553166181245092) q[73];
h q[73];
s q[73];
cx q[74], q[73];
sdg q[73];
h q[73];
rz(-0.9553166181245092) q[73];
h q[73];
s q[73];
s q[74];
cx q[74], q[73];
sdg q[74];
h q[74];
tdg q[74];
h q[74];
s q[74];
cz q[73], q[74];
sdg q[74];
h q[74];
t q[74];
h q[74];
s q[74];
cx q[74], q[73];
x q[71];
x q[72];
x q[70];
ccx q[71], q[72], q[172];
ccx q[172], q[70], q[173];
x q[70];
rz(0.021093750000000043) q[70];
cx q[73], q[74];
rz(-0.18984375000000042) q[74];
cx q[73], q[74];
cx q[70], q[74];
cx q[73], q[74];
rz(0.0632812500000004) q[74];
cx q[73], q[74];
cx q[70], q[74];
rz(0.04218750000000009) q[173];
cx q[73], q[173];
cx q[74], q[173];
rz(0.12656250000000038) q[173];
cx q[74], q[173];
cx q[73], q[173];
x q[70];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[172], q[70]; }
if (c[13]) { x q[173]; }
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[71], q[72]; }
if (c[12]) { x q[172]; }
x q[70];
x q[72];
x q[71];
cx q[74], q[73];
sdg q[74];
h q[74];
tdg q[74];
h q[74];
s q[74];
cz q[73], q[74];
sdg q[74];
h q[74];
t q[74];
h q[74];
s q[74];
cx q[74], q[73];
sdg q[74];
sdg q[73];
h q[73];
rz(0.9553166181245092) q[73];
h q[73];
s q[73];
cx q[74], q[73];
sdg q[73];
h q[73];
rz(0.9553166181245092) q[73];
h q[73];
s q[73];
cx q[74], q[73];
cx q[74], q[73];
sdg q[74];
h q[74];
tdg q[74];
h q[74];
s q[74];
cz q[73], q[74];
sdg q[74];
h q[74];
t q[74];
h q[74];
s q[74];
cx q[74], q[73];
h q[71];
h q[72];
sdg q[71];
cz q[71], q[72];
cx q[72], q[71];
h q[71];
cx q[71], q[72];
cx q[74], q[73];
ccx q[70], q[73], q[172];
cx q[74], q[73];
sdg q[71];
h q[71];
tdg q[71];
h q[71];
s q[71];
cz q[74], q[71];
sdg q[71];
h q[71];
s q[71];
h q[71];
s q[71];
cx q[172], q[71];
sdg q[71];
h q[71];
tdg q[71];
h q[71];
s q[71];
tdg q[71];
sdg q[71];
cx q[172], q[71];
tdg q[71];
z q[71];
sdg q[71];
h q[71];
tdg q[71];
h q[71];
s q[71];
cz q[74], q[71];
sdg q[71];
h q[71];
t q[71];
h q[71];
s q[71];
cx q[74], q[73];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[70], q[73]; }
if (c[12]) { x q[172]; }
cx q[74], q[73];
cx q[71], q[72];
h q[71];
cx q[72], q[71];
cz q[71], q[72];
s q[71];
h q[70];
h q[75];
sdg q[76];
cz q[76], q[77];
cx q[77], q[76];
h q[76];
cx q[76], q[77];
cx q[79], q[78];
ccx q[75], q[78], q[174];
cx q[79], q[78];
sdg q[76];
h q[76];
tdg q[76];
h q[76];
s q[76];
cz q[79], q[76];
sdg q[76];
h q[76];
t q[76];
h q[76];
s q[76];
z q[76];
t q[76];
cx q[174], q[76];
s q[76];
t q[76];
sdg q[76];
h q[76];
t q[76];
h q[76];
s q[76];
cx q[174], q[76];
sdg q[76];
h q[76];
sdg q[76];
h q[76];
s q[76];
cz q[79], q[76];
sdg q[76];
h q[76];
t q[76];
h q[76];
s q[76];
cx q[79], q[78];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[75], q[78]; }
if (c[14]) { x q[174]; }
cx q[79], q[78];
cx q[76], q[77];
h q[76];
cx q[77], q[76];
cz q[76], q[77];
s q[76];
h q[76];
h q[77];
cx q[79], q[78];
sdg q[79];
h q[79];
tdg q[79];
h q[79];
s q[79];
cz q[78], q[79];
sdg q[79];
h q[79];
t q[79];
h q[79];
s q[79];
cx q[79], q[78];
cx q[79], q[78];
sdg q[78];
h q[78];
rz(-0.9553166181245092) q[78];
h q[78];
s q[78];
cx q[79], q[78];
sdg q[78];
h q[78];
rz(-0.9553166181245092) q[78];
h q[78];
s q[78];
s q[79];
cx q[79], q[78];
sdg q[79];
h q[79];
tdg q[79];
h q[79];
s q[79];
cz q[78], q[79];
sdg q[79];
h q[79];
t q[79];
h q[79];
s q[79];
cx q[79], q[78];
x q[76];
x q[77];
x q[75];
ccx q[76], q[77], q[174];
ccx q[174], q[75], q[175];
x q[75];
rz(0.021093750000000043) q[75];
cx q[78], q[79];
rz(-0.18984375000000042) q[79];
cx q[78], q[79];
cx q[75], q[79];
cx q[78], q[79];
rz(0.0632812500000004) q[79];
cx q[78], q[79];
cx q[75], q[79];
rz(0.04218750000000009) q[175];
cx q[78], q[175];
cx q[79], q[175];
rz(0.12656250000000038) q[175];
cx q[79], q[175];
cx q[78], q[175];
x q[75];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[174], q[75]; }
if (c[15]) { x q[175]; }
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[76], q[77]; }
if (c[14]) { x q[174]; }
x q[75];
x q[77];
x q[76];
cx q[79], q[78];
sdg q[79];
h q[79];
tdg q[79];
h q[79];
s q[79];
cz q[78], q[79];
sdg q[79];
h q[79];
t q[79];
h q[79];
s q[79];
cx q[79], q[78];
sdg q[79];
sdg q[78];
h q[78];
rz(0.9553166181245092) q[78];
h q[78];
s q[78];
cx q[79], q[78];
sdg q[78];
h q[78];
rz(0.9553166181245092) q[78];
h q[78];
s q[78];
cx q[79], q[78];
cx q[79], q[78];
sdg q[79];
h q[79];
tdg q[79];
h q[79];
s q[79];
cz q[78], q[79];
sdg q[79];
h q[79];
t q[79];
h q[79];
s q[79];
cx q[79], q[78];
h q[76];
h q[77];
sdg q[76];
cz q[76], q[77];
cx q[77], q[76];
h q[76];
cx q[76], q[77];
cx q[79], q[78];
ccx q[75], q[78], q[174];
cx q[79], q[78];
sdg q[76];
h q[76];
tdg q[76];
h q[76];
s q[76];
cz q[79], q[76];
sdg q[76];
h q[76];
s q[76];
h q[76];
s q[76];
cx q[174], q[76];
sdg q[76];
h q[76];
tdg q[76];
h q[76];
s q[76];
tdg q[76];
sdg q[76];
cx q[174], q[76];
tdg q[76];
z q[76];
sdg q[76];
h q[76];
tdg q[76];
h q[76];
s q[76];
cz q[79], q[76];
sdg q[76];
h q[76];
t q[76];
h q[76];
s q[76];
cx q[79], q[78];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[75], q[78]; }
if (c[14]) { x q[174]; }
cx q[79], q[78];
cx q[76], q[77];
h q[76];
cx q[77], q[76];
cz q[76], q[77];
s q[76];
h q[75];
h q[80];
sdg q[81];
cz q[81], q[82];
cx q[82], q[81];
h q[81];
cx q[81], q[82];
cx q[84], q[83];
ccx q[80], q[83], q[160];
cx q[84], q[83];
sdg q[81];
h q[81];
tdg q[81];
h q[81];
s q[81];
cz q[84], q[81];
sdg q[81];
h q[81];
t q[81];
h q[81];
s q[81];
z q[81];
t q[81];
cx q[160], q[81];
s q[81];
t q[81];
sdg q[81];
h q[81];
t q[81];
h q[81];
s q[81];
cx q[160], q[81];
sdg q[81];
h q[81];
sdg q[81];
h q[81];
s q[81];
cz q[84], q[81];
sdg q[81];
h q[81];
t q[81];
h q[81];
s q[81];
cx q[84], q[83];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[80], q[83]; }
if (c[0]) { x q[160]; }
cx q[84], q[83];
cx q[81], q[82];
h q[81];
cx q[82], q[81];
cz q[81], q[82];
s q[81];
h q[81];
h q[82];
cx q[84], q[83];
sdg q[84];
h q[84];
tdg q[84];
h q[84];
s q[84];
cz q[83], q[84];
sdg q[84];
h q[84];
t q[84];
h q[84];
s q[84];
cx q[84], q[83];
cx q[84], q[83];
sdg q[83];
h q[83];
rz(-0.9553166181245092) q[83];
h q[83];
s q[83];
cx q[84], q[83];
sdg q[83];
h q[83];
rz(-0.9553166181245092) q[83];
h q[83];
s q[83];
s q[84];
cx q[84], q[83];
sdg q[84];
h q[84];
tdg q[84];
h q[84];
s q[84];
cz q[83], q[84];
sdg q[84];
h q[84];
t q[84];
h q[84];
s q[84];
cx q[84], q[83];
x q[81];
x q[82];
x q[80];
ccx q[81], q[82], q[160];
ccx q[160], q[80], q[161];
x q[80];
rz(0.021093750000000043) q[80];
cx q[83], q[84];
rz(-0.18984375000000042) q[84];
cx q[83], q[84];
cx q[80], q[84];
cx q[83], q[84];
rz(0.0632812500000004) q[84];
cx q[83], q[84];
cx q[80], q[84];
rz(0.04218750000000009) q[161];
cx q[83], q[161];
cx q[84], q[161];
rz(0.12656250000000038) q[161];
cx q[84], q[161];
cx q[83], q[161];
x q[80];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[160], q[80]; }
if (c[1]) { x q[161]; }
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[81], q[82]; }
if (c[0]) { x q[160]; }
x q[80];
x q[82];
x q[81];
cx q[84], q[83];
sdg q[84];
h q[84];
tdg q[84];
h q[84];
s q[84];
cz q[83], q[84];
sdg q[84];
h q[84];
t q[84];
h q[84];
s q[84];
cx q[84], q[83];
sdg q[84];
sdg q[83];
h q[83];
rz(0.9553166181245092) q[83];
h q[83];
s q[83];
cx q[84], q[83];
sdg q[83];
h q[83];
rz(0.9553166181245092) q[83];
h q[83];
s q[83];
cx q[84], q[83];
cx q[84], q[83];
sdg q[84];
h q[84];
tdg q[84];
h q[84];
s q[84];
cz q[83], q[84];
sdg q[84];
h q[84];
t q[84];
h q[84];
s q[84];
cx q[84], q[83];
h q[81];
h q[82];
sdg q[81];
cz q[81], q[82];
cx q[82], q[81];
h q[81];
cx q[81], q[82];
cx q[84], q[83];
ccx q[80], q[83], q[160];
cx q[84], q[83];
sdg q[81];
h q[81];
tdg q[81];
h q[81];
s q[81];
cz q[84], q[81];
sdg q[81];
h q[81];
s q[81];
h q[81];
s q[81];
cx q[160], q[81];
sdg q[81];
h q[81];
tdg q[81];
h q[81];
s q[81];
tdg q[81];
sdg q[81];
cx q[160], q[81];
tdg q[81];
z q[81];
sdg q[81];
h q[81];
tdg q[81];
h q[81];
s q[81];
cz q[84], q[81];
sdg q[81];
h q[81];
t q[81];
h q[81];
s q[81];
cx q[84], q[83];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[80], q[83]; }
if (c[0]) { x q[160]; }
cx q[84], q[83];
cx q[81], q[82];
h q[81];
cx q[82], q[81];
cz q[81], q[82];
s q[81];
h q[80];
h q[85];
sdg q[86];
cz q[86], q[87];
cx q[87], q[86];
h q[86];
cx q[86], q[87];
cx q[89], q[88];
ccx q[85], q[88], q[162];
cx q[89], q[88];
sdg q[86];
h q[86];
tdg q[86];
h q[86];
s q[86];
cz q[89], q[86];
sdg q[86];
h q[86];
t q[86];
h q[86];
s q[86];
z q[86];
t q[86];
cx q[162], q[86];
s q[86];
t q[86];
sdg q[86];
h q[86];
t q[86];
h q[86];
s q[86];
cx q[162], q[86];
sdg q[86];
h q[86];
sdg q[86];
h q[86];
s q[86];
cz q[89], q[86];
sdg q[86];
h q[86];
t q[86];
h q[86];
s q[86];
cx q[89], q[88];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[85], q[88]; }
if (c[2]) { x q[162]; }
cx q[89], q[88];
cx q[86], q[87];
h q[86];
cx q[87], q[86];
cz q[86], q[87];
s q[86];
h q[86];
h q[87];
cx q[89], q[88];
sdg q[89];
h q[89];
tdg q[89];
h q[89];
s q[89];
cz q[88], q[89];
sdg q[89];
h q[89];
t q[89];
h q[89];
s q[89];
cx q[89], q[88];
cx q[89], q[88];
sdg q[88];
h q[88];
rz(-0.9553166181245092) q[88];
h q[88];
s q[88];
cx q[89], q[88];
sdg q[88];
h q[88];
rz(-0.9553166181245092) q[88];
h q[88];
s q[88];
s q[89];
cx q[89], q[88];
sdg q[89];
h q[89];
tdg q[89];
h q[89];
s q[89];
cz q[88], q[89];
sdg q[89];
h q[89];
t q[89];
h q[89];
s q[89];
cx q[89], q[88];
x q[86];
x q[87];
x q[85];
ccx q[86], q[87], q[162];
ccx q[162], q[85], q[163];
x q[85];
rz(0.021093750000000043) q[85];
cx q[88], q[89];
rz(-0.18984375000000042) q[89];
cx q[88], q[89];
cx q[85], q[89];
cx q[88], q[89];
rz(0.0632812500000004) q[89];
cx q[88], q[89];
cx q[85], q[89];
rz(0.04218750000000009) q[163];
cx q[88], q[163];
cx q[89], q[163];
rz(0.12656250000000038) q[163];
cx q[89], q[163];
cx q[88], q[163];
x q[85];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[162], q[85]; }
if (c[3]) { x q[163]; }
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[86], q[87]; }
if (c[2]) { x q[162]; }
x q[85];
x q[87];
x q[86];
cx q[89], q[88];
sdg q[89];
h q[89];
tdg q[89];
h q[89];
s q[89];
cz q[88], q[89];
sdg q[89];
h q[89];
t q[89];
h q[89];
s q[89];
cx q[89], q[88];
sdg q[89];
sdg q[88];
h q[88];
rz(0.9553166181245092) q[88];
h q[88];
s q[88];
cx q[89], q[88];
sdg q[88];
h q[88];
rz(0.9553166181245092) q[88];
h q[88];
s q[88];
cx q[89], q[88];
cx q[89], q[88];
sdg q[89];
h q[89];
tdg q[89];
h q[89];
s q[89];
cz q[88], q[89];
sdg q[89];
h q[89];
t q[89];
h q[89];
s q[89];
cx q[89], q[88];
h q[86];
h q[87];
sdg q[86];
cz q[86], q[87];
cx q[87], q[86];
h q[86];
cx q[86], q[87];
cx q[89], q[88];
ccx q[85], q[88], q[162];
cx q[89], q[88];
sdg q[86];
h q[86];
tdg q[86];
h q[86];
s q[86];
cz q[89], q[86];
sdg q[86];
h q[86];
s q[86];
h q[86];
s q[86];
cx q[162], q[86];
sdg q[86];
h q[86];
tdg q[86];
h q[86];
s q[86];
tdg q[86];
sdg q[86];
cx q[162], q[86];
tdg q[86];
z q[86];
sdg q[86];
h q[86];
tdg q[86];
h q[86];
s q[86];
cz q[89], q[86];
sdg q[86];
h q[86];
t q[86];
h q[86];
s q[86];
cx q[89], q[88];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[85], q[88]; }
if (c[2]) { x q[162]; }
cx q[89], q[88];
cx q[86], q[87];
h q[86];
cx q[87], q[86];
cz q[86], q[87];
s q[86];
h q[85];
h q[90];
sdg q[91];
cz q[91], q[92];
cx q[92], q[91];
h q[91];
cx q[91], q[92];
cx q[94], q[93];
ccx q[90], q[93], q[164];
cx q[94], q[93];
sdg q[91];
h q[91];
tdg q[91];
h q[91];
s q[91];
cz q[94], q[91];
sdg q[91];
h q[91];
t q[91];
h q[91];
s q[91];
z q[91];
t q[91];
cx q[164], q[91];
s q[91];
t q[91];
sdg q[91];
h q[91];
t q[91];
h q[91];
s q[91];
cx q[164], q[91];
sdg q[91];
h q[91];
sdg q[91];
h q[91];
s q[91];
cz q[94], q[91];
sdg q[91];
h q[91];
t q[91];
h q[91];
s q[91];
cx q[94], q[93];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[90], q[93]; }
if (c[4]) { x q[164]; }
cx q[94], q[93];
cx q[91], q[92];
h q[91];
cx q[92], q[91];
cz q[91], q[92];
s q[91];
h q[91];
h q[92];
cx q[94], q[93];
sdg q[94];
h q[94];
tdg q[94];
h q[94];
s q[94];
cz q[93], q[94];
sdg q[94];
h q[94];
t q[94];
h q[94];
s q[94];
cx q[94], q[93];
cx q[94], q[93];
sdg q[93];
h q[93];
rz(-0.9553166181245092) q[93];
h q[93];
s q[93];
cx q[94], q[93];
sdg q[93];
h q[93];
rz(-0.9553166181245092) q[93];
h q[93];
s q[93];
s q[94];
cx q[94], q[93];
sdg q[94];
h q[94];
tdg q[94];
h q[94];
s q[94];
cz q[93], q[94];
sdg q[94];
h q[94];
t q[94];
h q[94];
s q[94];
cx q[94], q[93];
x q[91];
x q[92];
x q[90];
ccx q[91], q[92], q[164];
ccx q[164], q[90], q[165];
x q[90];
rz(0.021093750000000043) q[90];
cx q[93], q[94];
rz(-0.18984375000000042) q[94];
cx q[93], q[94];
cx q[90], q[94];
cx q[93], q[94];
rz(0.0632812500000004) q[94];
cx q[93], q[94];
cx q[90], q[94];
rz(0.04218750000000009) q[165];
cx q[93], q[165];
cx q[94], q[165];
rz(0.12656250000000038) q[165];
cx q[94], q[165];
cx q[93], q[165];
x q[90];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[164], q[90]; }
if (c[5]) { x q[165]; }
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[91], q[92]; }
if (c[4]) { x q[164]; }
x q[90];
x q[92];
x q[91];
cx q[94], q[93];
sdg q[94];
h q[94];
tdg q[94];
h q[94];
s q[94];
cz q[93], q[94];
sdg q[94];
h q[94];
t q[94];
h q[94];
s q[94];
cx q[94], q[93];
sdg q[94];
sdg q[93];
h q[93];
rz(0.9553166181245092) q[93];
h q[93];
s q[93];
cx q[94], q[93];
sdg q[93];
h q[93];
rz(0.9553166181245092) q[93];
h q[93];
s q[93];
cx q[94], q[93];
cx q[94], q[93];
sdg q[94];
h q[94];
tdg q[94];
h q[94];
s q[94];
cz q[93], q[94];
sdg q[94];
h q[94];
t q[94];
h q[94];
s q[94];
cx q[94], q[93];
h q[91];
h q[92];
sdg q[91];
cz q[91], q[92];
cx q[92], q[91];
h q[91];
cx q[91], q[92];
cx q[94], q[93];
ccx q[90], q[93], q[164];
cx q[94], q[93];
sdg q[91];
h q[91];
tdg q[91];
h q[91];
s q[91];
cz q[94], q[91];
sdg q[91];
h q[91];
s q[91];
h q[91];
s q[91];
cx q[164], q[91];
sdg q[91];
h q[91];
tdg q[91];
h q[91];
s q[91];
tdg q[91];
sdg q[91];
cx q[164], q[91];
tdg q[91];
z q[91];
sdg q[91];
h q[91];
tdg q[91];
h q[91];
s q[91];
cz q[94], q[91];
sdg q[91];
h q[91];
t q[91];
h q[91];
s q[91];
cx q[94], q[93];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[90], q[93]; }
if (c[4]) { x q[164]; }
cx q[94], q[93];
cx q[91], q[92];
h q[91];
cx q[92], q[91];
cz q[91], q[92];
s q[91];
h q[90];
h q[95];
sdg q[96];
cz q[96], q[97];
cx q[97], q[96];
h q[96];
cx q[96], q[97];
cx q[99], q[98];
ccx q[95], q[98], q[166];
cx q[99], q[98];
sdg q[96];
h q[96];
tdg q[96];
h q[96];
s q[96];
cz q[99], q[96];
sdg q[96];
h q[96];
t q[96];
h q[96];
s q[96];
z q[96];
t q[96];
cx q[166], q[96];
s q[96];
t q[96];
sdg q[96];
h q[96];
t q[96];
h q[96];
s q[96];
cx q[166], q[96];
sdg q[96];
h q[96];
sdg q[96];
h q[96];
s q[96];
cz q[99], q[96];
sdg q[96];
h q[96];
t q[96];
h q[96];
s q[96];
cx q[99], q[98];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[95], q[98]; }
if (c[6]) { x q[166]; }
cx q[99], q[98];
cx q[96], q[97];
h q[96];
cx q[97], q[96];
cz q[96], q[97];
s q[96];
h q[96];
h q[97];
cx q[99], q[98];
sdg q[99];
h q[99];
tdg q[99];
h q[99];
s q[99];
cz q[98], q[99];
sdg q[99];
h q[99];
t q[99];
h q[99];
s q[99];
cx q[99], q[98];
cx q[99], q[98];
sdg q[98];
h q[98];
rz(-0.9553166181245092) q[98];
h q[98];
s q[98];
cx q[99], q[98];
sdg q[98];
h q[98];
rz(-0.9553166181245092) q[98];
h q[98];
s q[98];
s q[99];
cx q[99], q[98];
sdg q[99];
h q[99];
tdg q[99];
h q[99];
s q[99];
cz q[98], q[99];
sdg q[99];
h q[99];
t q[99];
h q[99];
s q[99];
cx q[99], q[98];
x q[96];
x q[97];
x q[95];
ccx q[96], q[97], q[166];
ccx q[166], q[95], q[167];
x q[95];
rz(0.021093750000000043) q[95];
cx q[98], q[99];
rz(-0.18984375000000042) q[99];
cx q[98], q[99];
cx q[95], q[99];
cx q[98], q[99];
rz(0.0632812500000004) q[99];
cx q[98], q[99];
cx q[95], q[99];
rz(0.04218750000000009) q[167];
cx q[98], q[167];
cx q[99], q[167];
rz(0.12656250000000038) q[167];
cx q[99], q[167];
cx q[98], q[167];
x q[95];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[166], q[95]; }
if (c[7]) { x q[167]; }
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[96], q[97]; }
if (c[6]) { x q[166]; }
x q[95];
x q[97];
x q[96];
cx q[99], q[98];
sdg q[99];
h q[99];
tdg q[99];
h q[99];
s q[99];
cz q[98], q[99];
sdg q[99];
h q[99];
t q[99];
h q[99];
s q[99];
cx q[99], q[98];
sdg q[99];
sdg q[98];
h q[98];
rz(0.9553166181245092) q[98];
h q[98];
s q[98];
cx q[99], q[98];
sdg q[98];
h q[98];
rz(0.9553166181245092) q[98];
h q[98];
s q[98];
cx q[99], q[98];
cx q[99], q[98];
sdg q[99];
h q[99];
tdg q[99];
h q[99];
s q[99];
cz q[98], q[99];
sdg q[99];
h q[99];
t q[99];
h q[99];
s q[99];
cx q[99], q[98];
h q[96];
h q[97];
sdg q[96];
cz q[96], q[97];
cx q[97], q[96];
h q[96];
cx q[96], q[97];
cx q[99], q[98];
ccx q[95], q[98], q[166];
cx q[99], q[98];
sdg q[96];
h q[96];
tdg q[96];
h q[96];
s q[96];
cz q[99], q[96];
sdg q[96];
h q[96];
s q[96];
h q[96];
s q[96];
cx q[166], q[96];
sdg q[96];
h q[96];
tdg q[96];
h q[96];
s q[96];
tdg q[96];
sdg q[96];
cx q[166], q[96];
tdg q[96];
z q[96];
sdg q[96];
h q[96];
tdg q[96];
h q[96];
s q[96];
cz q[99], q[96];
sdg q[96];
h q[96];
t q[96];
h q[96];
s q[96];
cx q[99], q[98];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[95], q[98]; }
if (c[6]) { x q[166]; }
cx q[99], q[98];
cx q[96], q[97];
h q[96];
cx q[97], q[96];
cz q[96], q[97];
s q[96];
h q[95];
h q[100];
sdg q[101];
cz q[101], q[102];
cx q[102], q[101];
h q[101];
cx q[101], q[102];
cx q[104], q[103];
ccx q[100], q[103], q[168];
cx q[104], q[103];
sdg q[101];
h q[101];
tdg q[101];
h q[101];
s q[101];
cz q[104], q[101];
sdg q[101];
h q[101];
t q[101];
h q[101];
s q[101];
z q[101];
t q[101];
cx q[168], q[101];
s q[101];
t q[101];
sdg q[101];
h q[101];
t q[101];
h q[101];
s q[101];
cx q[168], q[101];
sdg q[101];
h q[101];
sdg q[101];
h q[101];
s q[101];
cz q[104], q[101];
sdg q[101];
h q[101];
t q[101];
h q[101];
s q[101];
cx q[104], q[103];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[100], q[103]; }
if (c[8]) { x q[168]; }
cx q[104], q[103];
cx q[101], q[102];
h q[101];
cx q[102], q[101];
cz q[101], q[102];
s q[101];
h q[101];
h q[102];
cx q[104], q[103];
sdg q[104];
h q[104];
tdg q[104];
h q[104];
s q[104];
cz q[103], q[104];
sdg q[104];
h q[104];
t q[104];
h q[104];
s q[104];
cx q[104], q[103];
cx q[104], q[103];
sdg q[103];
h q[103];
rz(-0.9553166181245092) q[103];
h q[103];
s q[103];
cx q[104], q[103];
sdg q[103];
h q[103];
rz(-0.9553166181245092) q[103];
h q[103];
s q[103];
s q[104];
cx q[104], q[103];
sdg q[104];
h q[104];
tdg q[104];
h q[104];
s q[104];
cz q[103], q[104];
sdg q[104];
h q[104];
t q[104];
h q[104];
s q[104];
cx q[104], q[103];
x q[101];
x q[102];
x q[100];
ccx q[101], q[102], q[168];
ccx q[168], q[100], q[169];
x q[100];
rz(0.021093750000000043) q[100];
cx q[103], q[104];
rz(-0.18984375000000042) q[104];
cx q[103], q[104];
cx q[100], q[104];
cx q[103], q[104];
rz(0.0632812500000004) q[104];
cx q[103], q[104];
cx q[100], q[104];
rz(0.04218750000000009) q[169];
cx q[103], q[169];
cx q[104], q[169];
rz(0.12656250000000038) q[169];
cx q[104], q[169];
cx q[103], q[169];
x q[100];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[168], q[100]; }
if (c[9]) { x q[169]; }
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[101], q[102]; }
if (c[8]) { x q[168]; }
x q[100];
x q[102];
x q[101];
cx q[104], q[103];
sdg q[104];
h q[104];
tdg q[104];
h q[104];
s q[104];
cz q[103], q[104];
sdg q[104];
h q[104];
t q[104];
h q[104];
s q[104];
cx q[104], q[103];
sdg q[104];
sdg q[103];
h q[103];
rz(0.9553166181245092) q[103];
h q[103];
s q[103];
cx q[104], q[103];
sdg q[103];
h q[103];
rz(0.9553166181245092) q[103];
h q[103];
s q[103];
cx q[104], q[103];
cx q[104], q[103];
sdg q[104];
h q[104];
tdg q[104];
h q[104];
s q[104];
cz q[103], q[104];
sdg q[104];
h q[104];
t q[104];
h q[104];
s q[104];
cx q[104], q[103];
h q[101];
h q[102];
sdg q[101];
cz q[101], q[102];
cx q[102], q[101];
h q[101];
cx q[101], q[102];
cx q[104], q[103];
ccx q[100], q[103], q[168];
cx q[104], q[103];
sdg q[101];
h q[101];
tdg q[101];
h q[101];
s q[101];
cz q[104], q[101];
sdg q[101];
h q[101];
s q[101];
h q[101];
s q[101];
cx q[168], q[101];
sdg q[101];
h q[101];
tdg q[101];
h q[101];
s q[101];
tdg q[101];
sdg q[101];
cx q[168], q[101];
tdg q[101];
z q[101];
sdg q[101];
h q[101];
tdg q[101];
h q[101];
s q[101];
cz q[104], q[101];
sdg q[101];
h q[101];
t q[101];
h q[101];
s q[101];
cx q[104], q[103];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[100], q[103]; }
if (c[8]) { x q[168]; }
cx q[104], q[103];
cx q[101], q[102];
h q[101];
cx q[102], q[101];
cz q[101], q[102];
s q[101];
h q[100];
h q[105];
sdg q[106];
cz q[106], q[107];
cx q[107], q[106];
h q[106];
cx q[106], q[107];
cx q[109], q[108];
ccx q[105], q[108], q[170];
cx q[109], q[108];
sdg q[106];
h q[106];
tdg q[106];
h q[106];
s q[106];
cz q[109], q[106];
sdg q[106];
h q[106];
t q[106];
h q[106];
s q[106];
z q[106];
t q[106];
cx q[170], q[106];
s q[106];
t q[106];
sdg q[106];
h q[106];
t q[106];
h q[106];
s q[106];
cx q[170], q[106];
sdg q[106];
h q[106];
sdg q[106];
h q[106];
s q[106];
cz q[109], q[106];
sdg q[106];
h q[106];
t q[106];
h q[106];
s q[106];
cx q[109], q[108];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[105], q[108]; }
if (c[10]) { x q[170]; }
cx q[109], q[108];
cx q[106], q[107];
h q[106];
cx q[107], q[106];
cz q[106], q[107];
s q[106];
h q[106];
h q[107];
cx q[109], q[108];
sdg q[109];
h q[109];
tdg q[109];
h q[109];
s q[109];
cz q[108], q[109];
sdg q[109];
h q[109];
t q[109];
h q[109];
s q[109];
cx q[109], q[108];
cx q[109], q[108];
sdg q[108];
h q[108];
rz(-0.9553166181245092) q[108];
h q[108];
s q[108];
cx q[109], q[108];
sdg q[108];
h q[108];
rz(-0.9553166181245092) q[108];
h q[108];
s q[108];
s q[109];
cx q[109], q[108];
sdg q[109];
h q[109];
tdg q[109];
h q[109];
s q[109];
cz q[108], q[109];
sdg q[109];
h q[109];
t q[109];
h q[109];
s q[109];
cx q[109], q[108];
x q[106];
x q[107];
x q[105];
ccx q[106], q[107], q[170];
ccx q[170], q[105], q[171];
x q[105];
rz(0.021093750000000043) q[105];
cx q[108], q[109];
rz(-0.18984375000000042) q[109];
cx q[108], q[109];
cx q[105], q[109];
cx q[108], q[109];
rz(0.0632812500000004) q[109];
cx q[108], q[109];
cx q[105], q[109];
rz(0.04218750000000009) q[171];
cx q[108], q[171];
cx q[109], q[171];
rz(0.12656250000000038) q[171];
cx q[109], q[171];
cx q[108], q[171];
x q[105];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[170], q[105]; }
if (c[11]) { x q[171]; }
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[106], q[107]; }
if (c[10]) { x q[170]; }
x q[105];
x q[107];
x q[106];
cx q[109], q[108];
sdg q[109];
h q[109];
tdg q[109];
h q[109];
s q[109];
cz q[108], q[109];
sdg q[109];
h q[109];
t q[109];
h q[109];
s q[109];
cx q[109], q[108];
sdg q[109];
sdg q[108];
h q[108];
rz(0.9553166181245092) q[108];
h q[108];
s q[108];
cx q[109], q[108];
sdg q[108];
h q[108];
rz(0.9553166181245092) q[108];
h q[108];
s q[108];
cx q[109], q[108];
cx q[109], q[108];
sdg q[109];
h q[109];
tdg q[109];
h q[109];
s q[109];
cz q[108], q[109];
sdg q[109];
h q[109];
t q[109];
h q[109];
s q[109];
cx q[109], q[108];
h q[106];
h q[107];
sdg q[106];
cz q[106], q[107];
cx q[107], q[106];
h q[106];
cx q[106], q[107];
cx q[109], q[108];
ccx q[105], q[108], q[170];
cx q[109], q[108];
sdg q[106];
h q[106];
tdg q[106];
h q[106];
s q[106];
cz q[109], q[106];
sdg q[106];
h q[106];
s q[106];
h q[106];
s q[106];
cx q[170], q[106];
sdg q[106];
h q[106];
tdg q[106];
h q[106];
s q[106];
tdg q[106];
sdg q[106];
cx q[170], q[106];
tdg q[106];
z q[106];
sdg q[106];
h q[106];
tdg q[106];
h q[106];
s q[106];
cz q[109], q[106];
sdg q[106];
h q[106];
t q[106];
h q[106];
s q[106];
cx q[109], q[108];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[105], q[108]; }
if (c[10]) { x q[170]; }
cx q[109], q[108];
cx q[106], q[107];
h q[106];
cx q[107], q[106];
cz q[106], q[107];
s q[106];
h q[105];
h q[110];
sdg q[111];
cz q[111], q[112];
cx q[112], q[111];
h q[111];
cx q[111], q[112];
cx q[114], q[113];
ccx q[110], q[113], q[172];
cx q[114], q[113];
sdg q[111];
h q[111];
tdg q[111];
h q[111];
s q[111];
cz q[114], q[111];
sdg q[111];
h q[111];
t q[111];
h q[111];
s q[111];
z q[111];
t q[111];
cx q[172], q[111];
s q[111];
t q[111];
sdg q[111];
h q[111];
t q[111];
h q[111];
s q[111];
cx q[172], q[111];
sdg q[111];
h q[111];
sdg q[111];
h q[111];
s q[111];
cz q[114], q[111];
sdg q[111];
h q[111];
t q[111];
h q[111];
s q[111];
cx q[114], q[113];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[110], q[113]; }
if (c[12]) { x q[172]; }
cx q[114], q[113];
cx q[111], q[112];
h q[111];
cx q[112], q[111];
cz q[111], q[112];
s q[111];
h q[111];
h q[112];
cx q[114], q[113];
sdg q[114];
h q[114];
tdg q[114];
h q[114];
s q[114];
cz q[113], q[114];
sdg q[114];
h q[114];
t q[114];
h q[114];
s q[114];
cx q[114], q[113];
cx q[114], q[113];
sdg q[113];
h q[113];
rz(-0.9553166181245092) q[113];
h q[113];
s q[113];
cx q[114], q[113];
sdg q[113];
h q[113];
rz(-0.9553166181245092) q[113];
h q[113];
s q[113];
s q[114];
cx q[114], q[113];
sdg q[114];
h q[114];
tdg q[114];
h q[114];
s q[114];
cz q[113], q[114];
sdg q[114];
h q[114];
t q[114];
h q[114];
s q[114];
cx q[114], q[113];
x q[111];
x q[112];
x q[110];
ccx q[111], q[112], q[172];
ccx q[172], q[110], q[173];
x q[110];
rz(0.021093750000000043) q[110];
cx q[113], q[114];
rz(-0.18984375000000042) q[114];
cx q[113], q[114];
cx q[110], q[114];
cx q[113], q[114];
rz(0.0632812500000004) q[114];
cx q[113], q[114];
cx q[110], q[114];
rz(0.04218750000000009) q[173];
cx q[113], q[173];
cx q[114], q[173];
rz(0.12656250000000038) q[173];
cx q[114], q[173];
cx q[113], q[173];
x q[110];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[172], q[110]; }
if (c[13]) { x q[173]; }
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[111], q[112]; }
if (c[12]) { x q[172]; }
x q[110];
x q[112];
x q[111];
cx q[114], q[113];
sdg q[114];
h q[114];
tdg q[114];
h q[114];
s q[114];
cz q[113], q[114];
sdg q[114];
h q[114];
t q[114];
h q[114];
s q[114];
cx q[114], q[113];
sdg q[114];
sdg q[113];
h q[113];
rz(0.9553166181245092) q[113];
h q[113];
s q[113];
cx q[114], q[113];
sdg q[113];
h q[113];
rz(0.9553166181245092) q[113];
h q[113];
s q[113];
cx q[114], q[113];
cx q[114], q[113];
sdg q[114];
h q[114];
tdg q[114];
h q[114];
s q[114];
cz q[113], q[114];
sdg q[114];
h q[114];
t q[114];
h q[114];
s q[114];
cx q[114], q[113];
h q[111];
h q[112];
sdg q[111];
cz q[111], q[112];
cx q[112], q[111];
h q[111];
cx q[111], q[112];
cx q[114], q[113];
ccx q[110], q[113], q[172];
cx q[114], q[113];
sdg q[111];
h q[111];
tdg q[111];
h q[111];
s q[111];
cz q[114], q[111];
sdg q[111];
h q[111];
s q[111];
h q[111];
s q[111];
cx q[172], q[111];
sdg q[111];
h q[111];
tdg q[111];
h q[111];
s q[111];
tdg q[111];
sdg q[111];
cx q[172], q[111];
tdg q[111];
z q[111];
sdg q[111];
h q[111];
tdg q[111];
h q[111];
s q[111];
cz q[114], q[111];
sdg q[111];
h q[111];
t q[111];
h q[111];
s q[111];
cx q[114], q[113];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[110], q[113]; }
if (c[12]) { x q[172]; }
cx q[114], q[113];
cx q[111], q[112];
h q[111];
cx q[112], q[111];
cz q[111], q[112];
s q[111];
h q[110];
h q[115];
sdg q[116];
cz q[116], q[117];
cx q[117], q[116];
h q[116];
cx q[116], q[117];
cx q[119], q[118];
ccx q[115], q[118], q[174];
cx q[119], q[118];
sdg q[116];
h q[116];
tdg q[116];
h q[116];
s q[116];
cz q[119], q[116];
sdg q[116];
h q[116];
t q[116];
h q[116];
s q[116];
z q[116];
t q[116];
cx q[174], q[116];
s q[116];
t q[116];
sdg q[116];
h q[116];
t q[116];
h q[116];
s q[116];
cx q[174], q[116];
sdg q[116];
h q[116];
sdg q[116];
h q[116];
s q[116];
cz q[119], q[116];
sdg q[116];
h q[116];
t q[116];
h q[116];
s q[116];
cx q[119], q[118];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[115], q[118]; }
if (c[14]) { x q[174]; }
cx q[119], q[118];
cx q[116], q[117];
h q[116];
cx q[117], q[116];
cz q[116], q[117];
s q[116];
h q[116];
h q[117];
cx q[119], q[118];
sdg q[119];
h q[119];
tdg q[119];
h q[119];
s q[119];
cz q[118], q[119];
sdg q[119];
h q[119];
t q[119];
h q[119];
s q[119];
cx q[119], q[118];
cx q[119], q[118];
sdg q[118];
h q[118];
rz(-0.9553166181245092) q[118];
h q[118];
s q[118];
cx q[119], q[118];
sdg q[118];
h q[118];
rz(-0.9553166181245092) q[118];
h q[118];
s q[118];
s q[119];
cx q[119], q[118];
sdg q[119];
h q[119];
tdg q[119];
h q[119];
s q[119];
cz q[118], q[119];
sdg q[119];
h q[119];
t q[119];
h q[119];
s q[119];
cx q[119], q[118];
x q[116];
x q[117];
x q[115];
ccx q[116], q[117], q[174];
ccx q[174], q[115], q[175];
x q[115];
rz(0.021093750000000043) q[115];
cx q[118], q[119];
rz(-0.18984375000000042) q[119];
cx q[118], q[119];
cx q[115], q[119];
cx q[118], q[119];
rz(0.0632812500000004) q[119];
cx q[118], q[119];
cx q[115], q[119];
rz(0.04218750000000009) q[175];
cx q[118], q[175];
cx q[119], q[175];
rz(0.12656250000000038) q[175];
cx q[119], q[175];
cx q[118], q[175];
x q[115];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[174], q[115]; }
if (c[15]) { x q[175]; }
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[116], q[117]; }
if (c[14]) { x q[174]; }
x q[115];
x q[117];
x q[116];
cx q[119], q[118];
sdg q[119];
h q[119];
tdg q[119];
h q[119];
s q[119];
cz q[118], q[119];
sdg q[119];
h q[119];
t q[119];
h q[119];
s q[119];
cx q[119], q[118];
sdg q[119];
sdg q[118];
h q[118];
rz(0.9553166181245092) q[118];
h q[118];
s q[118];
cx q[119], q[118];
sdg q[118];
h q[118];
rz(0.9553166181245092) q[118];
h q[118];
s q[118];
cx q[119], q[118];
cx q[119], q[118];
sdg q[119];
h q[119];
tdg q[119];
h q[119];
s q[119];
cz q[118], q[119];
sdg q[119];
h q[119];
t q[119];
h q[119];
s q[119];
cx q[119], q[118];
h q[116];
h q[117];
sdg q[116];
cz q[116], q[117];
cx q[117], q[116];
h q[116];
cx q[116], q[117];
cx q[119], q[118];
ccx q[115], q[118], q[174];
cx q[119], q[118];
sdg q[116];
h q[116];
tdg q[116];
h q[116];
s q[116];
cz q[119], q[116];
sdg q[116];
h q[116];
s q[116];
h q[116];
s q[116];
cx q[174], q[116];
sdg q[116];
h q[116];
tdg q[116];
h q[116];
s q[116];
tdg q[116];
sdg q[116];
cx q[174], q[116];
tdg q[116];
z q[116];
sdg q[116];
h q[116];
tdg q[116];
h q[116];
s q[116];
cz q[119], q[116];
sdg q[116];
h q[116];
t q[116];
h q[116];
s q[116];
cx q[119], q[118];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[115], q[118]; }
if (c[14]) { x q[174]; }
cx q[119], q[118];
cx q[116], q[117];
h q[116];
cx q[117], q[116];
cz q[116], q[117];
s q[116];
h q[115];
h q[120];
sdg q[121];
cz q[121], q[122];
cx q[122], q[121];
h q[121];
cx q[121], q[122];
cx q[124], q[123];
ccx q[120], q[123], q[160];
cx q[124], q[123];
sdg q[121];
h q[121];
tdg q[121];
h q[121];
s q[121];
cz q[124], q[121];
sdg q[121];
h q[121];
t q[121];
h q[121];
s q[121];
z q[121];
t q[121];
cx q[160], q[121];
s q[121];
t q[121];
sdg q[121];
h q[121];
t q[121];
h q[121];
s q[121];
cx q[160], q[121];
sdg q[121];
h q[121];
sdg q[121];
h q[121];
s q[121];
cz q[124], q[121];
sdg q[121];
h q[121];
t q[121];
h q[121];
s q[121];
cx q[124], q[123];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[120], q[123]; }
if (c[0]) { x q[160]; }
cx q[124], q[123];
cx q[121], q[122];
h q[121];
cx q[122], q[121];
cz q[121], q[122];
s q[121];
h q[121];
h q[122];
cx q[124], q[123];
sdg q[124];
h q[124];
tdg q[124];
h q[124];
s q[124];
cz q[123], q[124];
sdg q[124];
h q[124];
t q[124];
h q[124];
s q[124];
cx q[124], q[123];
cx q[124], q[123];
sdg q[123];
h q[123];
rz(-0.9553166181245092) q[123];
h q[123];
s q[123];
cx q[124], q[123];
sdg q[123];
h q[123];
rz(-0.9553166181245092) q[123];
h q[123];
s q[123];
s q[124];
cx q[124], q[123];
sdg q[124];
h q[124];
tdg q[124];
h q[124];
s q[124];
cz q[123], q[124];
sdg q[124];
h q[124];
t q[124];
h q[124];
s q[124];
cx q[124], q[123];
x q[121];
x q[122];
x q[120];
ccx q[121], q[122], q[160];
ccx q[160], q[120], q[161];
x q[120];
rz(0.021093750000000043) q[120];
cx q[123], q[124];
rz(-0.18984375000000042) q[124];
cx q[123], q[124];
cx q[120], q[124];
cx q[123], q[124];
rz(0.0632812500000004) q[124];
cx q[123], q[124];
cx q[120], q[124];
rz(0.04218750000000009) q[161];
cx q[123], q[161];
cx q[124], q[161];
rz(0.12656250000000038) q[161];
cx q[124], q[161];
cx q[123], q[161];
x q[120];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[160], q[120]; }
if (c[1]) { x q[161]; }
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[121], q[122]; }
if (c[0]) { x q[160]; }
x q[120];
x q[122];
x q[121];
cx q[124], q[123];
sdg q[124];
h q[124];
tdg q[124];
h q[124];
s q[124];
cz q[123], q[124];
sdg q[124];
h q[124];
t q[124];
h q[124];
s q[124];
cx q[124], q[123];
sdg q[124];
sdg q[123];
h q[123];
rz(0.9553166181245092) q[123];
h q[123];
s q[123];
cx q[124], q[123];
sdg q[123];
h q[123];
rz(0.9553166181245092) q[123];
h q[123];
s q[123];
cx q[124], q[123];
cx q[124], q[123];
sdg q[124];
h q[124];
tdg q[124];
h q[124];
s q[124];
cz q[123], q[124];
sdg q[124];
h q[124];
t q[124];
h q[124];
s q[124];
cx q[124], q[123];
h q[121];
h q[122];
sdg q[121];
cz q[121], q[122];
cx q[122], q[121];
h q[121];
cx q[121], q[122];
cx q[124], q[123];
ccx q[120], q[123], q[160];
cx q[124], q[123];
sdg q[121];
h q[121];
tdg q[121];
h q[121];
s q[121];
cz q[124], q[121];
sdg q[121];
h q[121];
s q[121];
h q[121];
s q[121];
cx q[160], q[121];
sdg q[121];
h q[121];
tdg q[121];
h q[121];
s q[121];
tdg q[121];
sdg q[121];
cx q[160], q[121];
tdg q[121];
z q[121];
sdg q[121];
h q[121];
tdg q[121];
h q[121];
s q[121];
cz q[124], q[121];
sdg q[121];
h q[121];
t q[121];
h q[121];
s q[121];
cx q[124], q[123];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[120], q[123]; }
if (c[0]) { x q[160]; }
cx q[124], q[123];
cx q[121], q[122];
h q[121];
cx q[122], q[121];
cz q[121], q[122];
s q[121];
h q[120];
h q[125];
sdg q[126];
cz q[126], q[127];
cx q[127], q[126];
h q[126];
cx q[126], q[127];
cx q[129], q[128];
ccx q[125], q[128], q[162];
cx q[129], q[128];
sdg q[126];
h q[126];
tdg q[126];
h q[126];
s q[126];
cz q[129], q[126];
sdg q[126];
h q[126];
t q[126];
h q[126];
s q[126];
z q[126];
t q[126];
cx q[162], q[126];
s q[126];
t q[126];
sdg q[126];
h q[126];
t q[126];
h q[126];
s q[126];
cx q[162], q[126];
sdg q[126];
h q[126];
sdg q[126];
h q[126];
s q[126];
cz q[129], q[126];
sdg q[126];
h q[126];
t q[126];
h q[126];
s q[126];
cx q[129], q[128];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[125], q[128]; }
if (c[2]) { x q[162]; }
cx q[129], q[128];
cx q[126], q[127];
h q[126];
cx q[127], q[126];
cz q[126], q[127];
s q[126];
h q[126];
h q[127];
cx q[129], q[128];
sdg q[129];
h q[129];
tdg q[129];
h q[129];
s q[129];
cz q[128], q[129];
sdg q[129];
h q[129];
t q[129];
h q[129];
s q[129];
cx q[129], q[128];
cx q[129], q[128];
sdg q[128];
h q[128];
rz(-0.9553166181245092) q[128];
h q[128];
s q[128];
cx q[129], q[128];
sdg q[128];
h q[128];
rz(-0.9553166181245092) q[128];
h q[128];
s q[128];
s q[129];
cx q[129], q[128];
sdg q[129];
h q[129];
tdg q[129];
h q[129];
s q[129];
cz q[128], q[129];
sdg q[129];
h q[129];
t q[129];
h q[129];
s q[129];
cx q[129], q[128];
x q[126];
x q[127];
x q[125];
ccx q[126], q[127], q[162];
ccx q[162], q[125], q[163];
x q[125];
rz(0.021093750000000043) q[125];
cx q[128], q[129];
rz(-0.18984375000000042) q[129];
cx q[128], q[129];
cx q[125], q[129];
cx q[128], q[129];
rz(0.0632812500000004) q[129];
cx q[128], q[129];
cx q[125], q[129];
rz(0.04218750000000009) q[163];
cx q[128], q[163];
cx q[129], q[163];
rz(0.12656250000000038) q[163];
cx q[129], q[163];
cx q[128], q[163];
x q[125];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[162], q[125]; }
if (c[3]) { x q[163]; }
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[126], q[127]; }
if (c[2]) { x q[162]; }
x q[125];
x q[127];
x q[126];
cx q[129], q[128];
sdg q[129];
h q[129];
tdg q[129];
h q[129];
s q[129];
cz q[128], q[129];
sdg q[129];
h q[129];
t q[129];
h q[129];
s q[129];
cx q[129], q[128];
sdg q[129];
sdg q[128];
h q[128];
rz(0.9553166181245092) q[128];
h q[128];
s q[128];
cx q[129], q[128];
sdg q[128];
h q[128];
rz(0.9553166181245092) q[128];
h q[128];
s q[128];
cx q[129], q[128];
cx q[129], q[128];
sdg q[129];
h q[129];
tdg q[129];
h q[129];
s q[129];
cz q[128], q[129];
sdg q[129];
h q[129];
t q[129];
h q[129];
s q[129];
cx q[129], q[128];
h q[126];
h q[127];
sdg q[126];
cz q[126], q[127];
cx q[127], q[126];
h q[126];
cx q[126], q[127];
cx q[129], q[128];
ccx q[125], q[128], q[162];
cx q[129], q[128];
sdg q[126];
h q[126];
tdg q[126];
h q[126];
s q[126];
cz q[129], q[126];
sdg q[126];
h q[126];
s q[126];
h q[126];
s q[126];
cx q[162], q[126];
sdg q[126];
h q[126];
tdg q[126];
h q[126];
s q[126];
tdg q[126];
sdg q[126];
cx q[162], q[126];
tdg q[126];
z q[126];
sdg q[126];
h q[126];
tdg q[126];
h q[126];
s q[126];
cz q[129], q[126];
sdg q[126];
h q[126];
t q[126];
h q[126];
s q[126];
cx q[129], q[128];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[125], q[128]; }
if (c[2]) { x q[162]; }
cx q[129], q[128];
cx q[126], q[127];
h q[126];
cx q[127], q[126];
cz q[126], q[127];
s q[126];
h q[125];
h q[130];
sdg q[131];
cz q[131], q[132];
cx q[132], q[131];
h q[131];
cx q[131], q[132];
cx q[134], q[133];
ccx q[130], q[133], q[164];
cx q[134], q[133];
sdg q[131];
h q[131];
tdg q[131];
h q[131];
s q[131];
cz q[134], q[131];
sdg q[131];
h q[131];
t q[131];
h q[131];
s q[131];
z q[131];
t q[131];
cx q[164], q[131];
s q[131];
t q[131];
sdg q[131];
h q[131];
t q[131];
h q[131];
s q[131];
cx q[164], q[131];
sdg q[131];
h q[131];
sdg q[131];
h q[131];
s q[131];
cz q[134], q[131];
sdg q[131];
h q[131];
t q[131];
h q[131];
s q[131];
cx q[134], q[133];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[130], q[133]; }
if (c[4]) { x q[164]; }
cx q[134], q[133];
cx q[131], q[132];
h q[131];
cx q[132], q[131];
cz q[131], q[132];
s q[131];
h q[131];
h q[132];
cx q[134], q[133];
sdg q[134];
h q[134];
tdg q[134];
h q[134];
s q[134];
cz q[133], q[134];
sdg q[134];
h q[134];
t q[134];
h q[134];
s q[134];
cx q[134], q[133];
cx q[134], q[133];
sdg q[133];
h q[133];
rz(-0.9553166181245092) q[133];
h q[133];
s q[133];
cx q[134], q[133];
sdg q[133];
h q[133];
rz(-0.9553166181245092) q[133];
h q[133];
s q[133];
s q[134];
cx q[134], q[133];
sdg q[134];
h q[134];
tdg q[134];
h q[134];
s q[134];
cz q[133], q[134];
sdg q[134];
h q[134];
t q[134];
h q[134];
s q[134];
cx q[134], q[133];
x q[131];
x q[132];
x q[130];
ccx q[131], q[132], q[164];
ccx q[164], q[130], q[165];
x q[130];
rz(0.021093750000000043) q[130];
cx q[133], q[134];
rz(-0.18984375000000042) q[134];
cx q[133], q[134];
cx q[130], q[134];
cx q[133], q[134];
rz(0.0632812500000004) q[134];
cx q[133], q[134];
cx q[130], q[134];
rz(0.04218750000000009) q[165];
cx q[133], q[165];
cx q[134], q[165];
rz(0.12656250000000038) q[165];
cx q[134], q[165];
cx q[133], q[165];
x q[130];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[164], q[130]; }
if (c[5]) { x q[165]; }
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[131], q[132]; }
if (c[4]) { x q[164]; }
x q[130];
x q[132];
x q[131];
cx q[134], q[133];
sdg q[134];
h q[134];
tdg q[134];
h q[134];
s q[134];
cz q[133], q[134];
sdg q[134];
h q[134];
t q[134];
h q[134];
s q[134];
cx q[134], q[133];
sdg q[134];
sdg q[133];
h q[133];
rz(0.9553166181245092) q[133];
h q[133];
s q[133];
cx q[134], q[133];
sdg q[133];
h q[133];
rz(0.9553166181245092) q[133];
h q[133];
s q[133];
cx q[134], q[133];
cx q[134], q[133];
sdg q[134];
h q[134];
tdg q[134];
h q[134];
s q[134];
cz q[133], q[134];
sdg q[134];
h q[134];
t q[134];
h q[134];
s q[134];
cx q[134], q[133];
h q[131];
h q[132];
sdg q[131];
cz q[131], q[132];
cx q[132], q[131];
h q[131];
cx q[131], q[132];
cx q[134], q[133];
ccx q[130], q[133], q[164];
cx q[134], q[133];
sdg q[131];
h q[131];
tdg q[131];
h q[131];
s q[131];
cz q[134], q[131];
sdg q[131];
h q[131];
s q[131];
h q[131];
s q[131];
cx q[164], q[131];
sdg q[131];
h q[131];
tdg q[131];
h q[131];
s q[131];
tdg q[131];
sdg q[131];
cx q[164], q[131];
tdg q[131];
z q[131];
sdg q[131];
h q[131];
tdg q[131];
h q[131];
s q[131];
cz q[134], q[131];
sdg q[131];
h q[131];
t q[131];
h q[131];
s q[131];
cx q[134], q[133];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[130], q[133]; }
if (c[4]) { x q[164]; }
cx q[134], q[133];
cx q[131], q[132];
h q[131];
cx q[132], q[131];
cz q[131], q[132];
s q[131];
h q[130];
h q[135];
sdg q[136];
cz q[136], q[137];
cx q[137], q[136];
h q[136];
cx q[136], q[137];
cx q[139], q[138];
ccx q[135], q[138], q[166];
cx q[139], q[138];
sdg q[136];
h q[136];
tdg q[136];
h q[136];
s q[136];
cz q[139], q[136];
sdg q[136];
h q[136];
t q[136];
h q[136];
s q[136];
z q[136];
t q[136];
cx q[166], q[136];
s q[136];
t q[136];
sdg q[136];
h q[136];
t q[136];
h q[136];
s q[136];
cx q[166], q[136];
sdg q[136];
h q[136];
sdg q[136];
h q[136];
s q[136];
cz q[139], q[136];
sdg q[136];
h q[136];
t q[136];
h q[136];
s q[136];
cx q[139], q[138];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[135], q[138]; }
if (c[6]) { x q[166]; }
cx q[139], q[138];
cx q[136], q[137];
h q[136];
cx q[137], q[136];
cz q[136], q[137];
s q[136];
h q[136];
h q[137];
cx q[139], q[138];
sdg q[139];
h q[139];
tdg q[139];
h q[139];
s q[139];
cz q[138], q[139];
sdg q[139];
h q[139];
t q[139];
h q[139];
s q[139];
cx q[139], q[138];
cx q[139], q[138];
sdg q[138];
h q[138];
rz(-0.9553166181245092) q[138];
h q[138];
s q[138];
cx q[139], q[138];
sdg q[138];
h q[138];
rz(-0.9553166181245092) q[138];
h q[138];
s q[138];
s q[139];
cx q[139], q[138];
sdg q[139];
h q[139];
tdg q[139];
h q[139];
s q[139];
cz q[138], q[139];
sdg q[139];
h q[139];
t q[139];
h q[139];
s q[139];
cx q[139], q[138];
x q[136];
x q[137];
x q[135];
ccx q[136], q[137], q[166];
ccx q[166], q[135], q[167];
x q[135];
rz(0.021093750000000043) q[135];
cx q[138], q[139];
rz(-0.18984375000000042) q[139];
cx q[138], q[139];
cx q[135], q[139];
cx q[138], q[139];
rz(0.0632812500000004) q[139];
cx q[138], q[139];
cx q[135], q[139];
rz(0.04218750000000009) q[167];
cx q[138], q[167];
cx q[139], q[167];
rz(0.12656250000000038) q[167];
cx q[139], q[167];
cx q[138], q[167];
x q[135];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[166], q[135]; }
if (c[7]) { x q[167]; }
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[136], q[137]; }
if (c[6]) { x q[166]; }
x q[135];
x q[137];
x q[136];
cx q[139], q[138];
sdg q[139];
h q[139];
tdg q[139];
h q[139];
s q[139];
cz q[138], q[139];
sdg q[139];
h q[139];
t q[139];
h q[139];
s q[139];
cx q[139], q[138];
sdg q[139];
sdg q[138];
h q[138];
rz(0.9553166181245092) q[138];
h q[138];
s q[138];
cx q[139], q[138];
sdg q[138];
h q[138];
rz(0.9553166181245092) q[138];
h q[138];
s q[138];
cx q[139], q[138];
cx q[139], q[138];
sdg q[139];
h q[139];
tdg q[139];
h q[139];
s q[139];
cz q[138], q[139];
sdg q[139];
h q[139];
t q[139];
h q[139];
s q[139];
cx q[139], q[138];
h q[136];
h q[137];
sdg q[136];
cz q[136], q[137];
cx q[137], q[136];
h q[136];
cx q[136], q[137];
cx q[139], q[138];
ccx q[135], q[138], q[166];
cx q[139], q[138];
sdg q[136];
h q[136];
tdg q[136];
h q[136];
s q[136];
cz q[139], q[136];
sdg q[136];
h q[136];
s q[136];
h q[136];
s q[136];
cx q[166], q[136];
sdg q[136];
h q[136];
tdg q[136];
h q[136];
s q[136];
tdg q[136];
sdg q[136];
cx q[166], q[136];
tdg q[136];
z q[136];
sdg q[136];
h q[136];
tdg q[136];
h q[136];
s q[136];
cz q[139], q[136];
sdg q[136];
h q[136];
t q[136];
h q[136];
s q[136];
cx q[139], q[138];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[135], q[138]; }
if (c[6]) { x q[166]; }
cx q[139], q[138];
cx q[136], q[137];
h q[136];
cx q[137], q[136];
cz q[136], q[137];
s q[136];
h q[135];
h q[140];
sdg q[141];
cz q[141], q[142];
cx q[142], q[141];
h q[141];
cx q[141], q[142];
cx q[144], q[143];
ccx q[140], q[143], q[168];
cx q[144], q[143];
sdg q[141];
h q[141];
tdg q[141];
h q[141];
s q[141];
cz q[144], q[141];
sdg q[141];
h q[141];
t q[141];
h q[141];
s q[141];
z q[141];
t q[141];
cx q[168], q[141];
s q[141];
t q[141];
sdg q[141];
h q[141];
t q[141];
h q[141];
s q[141];
cx q[168], q[141];
sdg q[141];
h q[141];
sdg q[141];
h q[141];
s q[141];
cz q[144], q[141];
sdg q[141];
h q[141];
t q[141];
h q[141];
s q[141];
cx q[144], q[143];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[140], q[143]; }
if (c[8]) { x q[168]; }
cx q[144], q[143];
cx q[141], q[142];
h q[141];
cx q[142], q[141];
cz q[141], q[142];
s q[141];
h q[141];
h q[142];
cx q[144], q[143];
sdg q[144];
h q[144];
tdg q[144];
h q[144];
s q[144];
cz q[143], q[144];
sdg q[144];
h q[144];
t q[144];
h q[144];
s q[144];
cx q[144], q[143];
cx q[144], q[143];
sdg q[143];
h q[143];
rz(-0.9553166181245092) q[143];
h q[143];
s q[143];
cx q[144], q[143];
sdg q[143];
h q[143];
rz(-0.9553166181245092) q[143];
h q[143];
s q[143];
s q[144];
cx q[144], q[143];
sdg q[144];
h q[144];
tdg q[144];
h q[144];
s q[144];
cz q[143], q[144];
sdg q[144];
h q[144];
t q[144];
h q[144];
s q[144];
cx q[144], q[143];
x q[141];
x q[142];
x q[140];
ccx q[141], q[142], q[168];
ccx q[168], q[140], q[169];
x q[140];
rz(0.021093750000000043) q[140];
cx q[143], q[144];
rz(-0.18984375000000042) q[144];
cx q[143], q[144];
cx q[140], q[144];
cx q[143], q[144];
rz(0.0632812500000004) q[144];
cx q[143], q[144];
cx q[140], q[144];
rz(0.04218750000000009) q[169];
cx q[143], q[169];
cx q[144], q[169];
rz(0.12656250000000038) q[169];
cx q[144], q[169];
cx q[143], q[169];
x q[140];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[168], q[140]; }
if (c[9]) { x q[169]; }
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[141], q[142]; }
if (c[8]) { x q[168]; }
x q[140];
x q[142];
x q[141];
cx q[144], q[143];
sdg q[144];
h q[144];
tdg q[144];
h q[144];
s q[144];
cz q[143], q[144];
sdg q[144];
h q[144];
t q[144];
h q[144];
s q[144];
cx q[144], q[143];
sdg q[144];
sdg q[143];
h q[143];
rz(0.9553166181245092) q[143];
h q[143];
s q[143];
cx q[144], q[143];
sdg q[143];
h q[143];
rz(0.9553166181245092) q[143];
h q[143];
s q[143];
cx q[144], q[143];
cx q[144], q[143];
sdg q[144];
h q[144];
tdg q[144];
h q[144];
s q[144];
cz q[143], q[144];
sdg q[144];
h q[144];
t q[144];
h q[144];
s q[144];
cx q[144], q[143];
h q[141];
h q[142];
sdg q[141];
cz q[141], q[142];
cx q[142], q[141];
h q[141];
cx q[141], q[142];
cx q[144], q[143];
ccx q[140], q[143], q[168];
cx q[144], q[143];
sdg q[141];
h q[141];
tdg q[141];
h q[141];
s q[141];
cz q[144], q[141];
sdg q[141];
h q[141];
s q[141];
h q[141];
s q[141];
cx q[168], q[141];
sdg q[141];
h q[141];
tdg q[141];
h q[141];
s q[141];
tdg q[141];
sdg q[141];
cx q[168], q[141];
tdg q[141];
z q[141];
sdg q[141];
h q[141];
tdg q[141];
h q[141];
s q[141];
cz q[144], q[141];
sdg q[141];
h q[141];
t q[141];
h q[141];
s q[141];
cx q[144], q[143];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[140], q[143]; }
if (c[8]) { x q[168]; }
cx q[144], q[143];
cx q[141], q[142];
h q[141];
cx q[142], q[141];
cz q[141], q[142];
s q[141];
h q[140];
h q[145];
sdg q[146];
cz q[146], q[147];
cx q[147], q[146];
h q[146];
cx q[146], q[147];
cx q[149], q[148];
ccx q[145], q[148], q[170];
cx q[149], q[148];
sdg q[146];
h q[146];
tdg q[146];
h q[146];
s q[146];
cz q[149], q[146];
sdg q[146];
h q[146];
t q[146];
h q[146];
s q[146];
z q[146];
t q[146];
cx q[170], q[146];
s q[146];
t q[146];
sdg q[146];
h q[146];
t q[146];
h q[146];
s q[146];
cx q[170], q[146];
sdg q[146];
h q[146];
sdg q[146];
h q[146];
s q[146];
cz q[149], q[146];
sdg q[146];
h q[146];
t q[146];
h q[146];
s q[146];
cx q[149], q[148];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[145], q[148]; }
if (c[10]) { x q[170]; }
cx q[149], q[148];
cx q[146], q[147];
h q[146];
cx q[147], q[146];
cz q[146], q[147];
s q[146];
h q[146];
h q[147];
cx q[149], q[148];
sdg q[149];
h q[149];
tdg q[149];
h q[149];
s q[149];
cz q[148], q[149];
sdg q[149];
h q[149];
t q[149];
h q[149];
s q[149];
cx q[149], q[148];
cx q[149], q[148];
sdg q[148];
h q[148];
rz(-0.9553166181245092) q[148];
h q[148];
s q[148];
cx q[149], q[148];
sdg q[148];
h q[148];
rz(-0.9553166181245092) q[148];
h q[148];
s q[148];
s q[149];
cx q[149], q[148];
sdg q[149];
h q[149];
tdg q[149];
h q[149];
s q[149];
cz q[148], q[149];
sdg q[149];
h q[149];
t q[149];
h q[149];
s q[149];
cx q[149], q[148];
x q[146];
x q[147];
x q[145];
ccx q[146], q[147], q[170];
ccx q[170], q[145], q[171];
x q[145];
rz(0.021093750000000043) q[145];
cx q[148], q[149];
rz(-0.18984375000000042) q[149];
cx q[148], q[149];
cx q[145], q[149];
cx q[148], q[149];
rz(0.0632812500000004) q[149];
cx q[148], q[149];
cx q[145], q[149];
rz(0.04218750000000009) q[171];
cx q[148], q[171];
cx q[149], q[171];
rz(0.12656250000000038) q[171];
cx q[149], q[171];
cx q[148], q[171];
x q[145];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[170], q[145]; }
if (c[11]) { x q[171]; }
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[146], q[147]; }
if (c[10]) { x q[170]; }
x q[145];
x q[147];
x q[146];
cx q[149], q[148];
sdg q[149];
h q[149];
tdg q[149];
h q[149];
s q[149];
cz q[148], q[149];
sdg q[149];
h q[149];
t q[149];
h q[149];
s q[149];
cx q[149], q[148];
sdg q[149];
sdg q[148];
h q[148];
rz(0.9553166181245092) q[148];
h q[148];
s q[148];
cx q[149], q[148];
sdg q[148];
h q[148];
rz(0.9553166181245092) q[148];
h q[148];
s q[148];
cx q[149], q[148];
cx q[149], q[148];
sdg q[149];
h q[149];
tdg q[149];
h q[149];
s q[149];
cz q[148], q[149];
sdg q[149];
h q[149];
t q[149];
h q[149];
s q[149];
cx q[149], q[148];
h q[146];
h q[147];
sdg q[146];
cz q[146], q[147];
cx q[147], q[146];
h q[146];
cx q[146], q[147];
cx q[149], q[148];
ccx q[145], q[148], q[170];
cx q[149], q[148];
sdg q[146];
h q[146];
tdg q[146];
h q[146];
s q[146];
cz q[149], q[146];
sdg q[146];
h q[146];
s q[146];
h q[146];
s q[146];
cx q[170], q[146];
sdg q[146];
h q[146];
tdg q[146];
h q[146];
s q[146];
tdg q[146];
sdg q[146];
cx q[170], q[146];
tdg q[146];
z q[146];
sdg q[146];
h q[146];
tdg q[146];
h q[146];
s q[146];
cz q[149], q[146];
sdg q[146];
h q[146];
t q[146];
h q[146];
s q[146];
cx q[149], q[148];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[145], q[148]; }
if (c[10]) { x q[170]; }
cx q[149], q[148];
cx q[146], q[147];
h q[146];
cx q[147], q[146];
cz q[146], q[147];
s q[146];
h q[145];
h q[150];
sdg q[151];
cz q[151], q[152];
cx q[152], q[151];
h q[151];
cx q[151], q[152];
cx q[154], q[153];
ccx q[150], q[153], q[172];
cx q[154], q[153];
sdg q[151];
h q[151];
tdg q[151];
h q[151];
s q[151];
cz q[154], q[151];
sdg q[151];
h q[151];
t q[151];
h q[151];
s q[151];
z q[151];
t q[151];
cx q[172], q[151];
s q[151];
t q[151];
sdg q[151];
h q[151];
t q[151];
h q[151];
s q[151];
cx q[172], q[151];
sdg q[151];
h q[151];
sdg q[151];
h q[151];
s q[151];
cz q[154], q[151];
sdg q[151];
h q[151];
t q[151];
h q[151];
s q[151];
cx q[154], q[153];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[150], q[153]; }
if (c[12]) { x q[172]; }
cx q[154], q[153];
cx q[151], q[152];
h q[151];
cx q[152], q[151];
cz q[151], q[152];
s q[151];
h q[151];
h q[152];
cx q[154], q[153];
sdg q[154];
h q[154];
tdg q[154];
h q[154];
s q[154];
cz q[153], q[154];
sdg q[154];
h q[154];
t q[154];
h q[154];
s q[154];
cx q[154], q[153];
cx q[154], q[153];
sdg q[153];
h q[153];
rz(-0.9553166181245092) q[153];
h q[153];
s q[153];
cx q[154], q[153];
sdg q[153];
h q[153];
rz(-0.9553166181245092) q[153];
h q[153];
s q[153];
s q[154];
cx q[154], q[153];
sdg q[154];
h q[154];
tdg q[154];
h q[154];
s q[154];
cz q[153], q[154];
sdg q[154];
h q[154];
t q[154];
h q[154];
s q[154];
cx q[154], q[153];
x q[151];
x q[152];
x q[150];
ccx q[151], q[152], q[172];
ccx q[172], q[150], q[173];
x q[150];
rz(0.021093750000000043) q[150];
cx q[153], q[154];
rz(-0.18984375000000042) q[154];
cx q[153], q[154];
cx q[150], q[154];
cx q[153], q[154];
rz(0.0632812500000004) q[154];
cx q[153], q[154];
cx q[150], q[154];
rz(0.04218750000000009) q[173];
cx q[153], q[173];
cx q[154], q[173];
rz(0.12656250000000038) q[173];
cx q[154], q[173];
cx q[153], q[173];
x q[150];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[172], q[150]; }
if (c[13]) { x q[173]; }
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[151], q[152]; }
if (c[12]) { x q[172]; }
x q[150];
x q[152];
x q[151];
cx q[154], q[153];
sdg q[154];
h q[154];
tdg q[154];
h q[154];
s q[154];
cz q[153], q[154];
sdg q[154];
h q[154];
t q[154];
h q[154];
s q[154];
cx q[154], q[153];
sdg q[154];
sdg q[153];
h q[153];
rz(0.9553166181245092) q[153];
h q[153];
s q[153];
cx q[154], q[153];
sdg q[153];
h q[153];
rz(0.9553166181245092) q[153];
h q[153];
s q[153];
cx q[154], q[153];
cx q[154], q[153];
sdg q[154];
h q[154];
tdg q[154];
h q[154];
s q[154];
cz q[153], q[154];
sdg q[154];
h q[154];
t q[154];
h q[154];
s q[154];
cx q[154], q[153];
h q[151];
h q[152];
sdg q[151];
cz q[151], q[152];
cx q[152], q[151];
h q[151];
cx q[151], q[152];
cx q[154], q[153];
ccx q[150], q[153], q[172];
cx q[154], q[153];
sdg q[151];
h q[151];
tdg q[151];
h q[151];
s q[151];
cz q[154], q[151];
sdg q[151];
h q[151];
s q[151];
h q[151];
s q[151];
cx q[172], q[151];
sdg q[151];
h q[151];
tdg q[151];
h q[151];
s q[151];
tdg q[151];
sdg q[151];
cx q[172], q[151];
tdg q[151];
z q[151];
sdg q[151];
h q[151];
tdg q[151];
h q[151];
s q[151];
cz q[154], q[151];
sdg q[151];
h q[151];
t q[151];
h q[151];
s q[151];
cx q[154], q[153];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[150], q[153]; }
if (c[12]) { x q[172]; }
cx q[154], q[153];
cx q[151], q[152];
h q[151];
cx q[152], q[151];
cz q[151], q[152];
s q[151];
h q[150];
h q[155];
sdg q[156];
cz q[156], q[157];
cx q[157], q[156];
h q[156];
cx q[156], q[157];
cx q[159], q[158];
ccx q[155], q[158], q[174];
cx q[159], q[158];
sdg q[156];
h q[156];
tdg q[156];
h q[156];
s q[156];
cz q[159], q[156];
sdg q[156];
h q[156];
t q[156];
h q[156];
s q[156];
z q[156];
t q[156];
cx q[174], q[156];
s q[156];
t q[156];
sdg q[156];
h q[156];
t q[156];
h q[156];
s q[156];
cx q[174], q[156];
sdg q[156];
h q[156];
sdg q[156];
h q[156];
s q[156];
cz q[159], q[156];
sdg q[156];
h q[156];
t q[156];
h q[156];
s q[156];
cx q[159], q[158];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[155], q[158]; }
if (c[14]) { x q[174]; }
cx q[159], q[158];
cx q[156], q[157];
h q[156];
cx q[157], q[156];
cz q[156], q[157];
s q[156];
h q[156];
h q[157];
cx q[159], q[158];
sdg q[159];
h q[159];
tdg q[159];
h q[159];
s q[159];
cz q[158], q[159];
sdg q[159];
h q[159];
t q[159];
h q[159];
s q[159];
cx q[159], q[158];
cx q[159], q[158];
sdg q[158];
h q[158];
rz(-0.9553166181245092) q[158];
h q[158];
s q[158];
cx q[159], q[158];
sdg q[158];
h q[158];
rz(-0.9553166181245092) q[158];
h q[158];
s q[158];
s q[159];
cx q[159], q[158];
sdg q[159];
h q[159];
tdg q[159];
h q[159];
s q[159];
cz q[158], q[159];
sdg q[159];
h q[159];
t q[159];
h q[159];
s q[159];
cx q[159], q[158];
x q[156];
x q[157];
x q[155];
ccx q[156], q[157], q[174];
ccx q[174], q[155], q[175];
x q[155];
rz(0.021093750000000043) q[155];
cx q[158], q[159];
rz(-0.18984375000000042) q[159];
cx q[158], q[159];
cx q[155], q[159];
cx q[158], q[159];
rz(0.0632812500000004) q[159];
cx q[158], q[159];
cx q[155], q[159];
rz(0.04218750000000009) q[175];
cx q[158], q[175];
cx q[159], q[175];
rz(0.12656250000000038) q[175];
cx q[159], q[175];
cx q[158], q[175];
x q[155];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[174], q[155]; }
if (c[15]) { x q[175]; }
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[156], q[157]; }
if (c[14]) { x q[174]; }
x q[155];
x q[157];
x q[156];
cx q[159], q[158];
sdg q[159];
h q[159];
tdg q[159];
h q[159];
s q[159];
cz q[158], q[159];
sdg q[159];
h q[159];
t q[159];
h q[159];
s q[159];
cx q[159], q[158];
sdg q[159];
sdg q[158];
h q[158];
rz(0.9553166181245092) q[158];
h q[158];
s q[158];
cx q[159], q[158];
sdg q[158];
h q[158];
rz(0.9553166181245092) q[158];
h q[158];
s q[158];
cx q[159], q[158];
cx q[159], q[158];
sdg q[159];
h q[159];
tdg q[159];
h q[159];
s q[159];
cz q[158], q[159];
sdg q[159];
h q[159];
t q[159];
h q[159];
s q[159];
cx q[159], q[158];
h q[156];
h q[157];
sdg q[156];
cz q[156], q[157];
cx q[157], q[156];
h q[156];
cx q[156], q[157];
cx q[159], q[158];
ccx q[155], q[158], q[174];
cx q[159], q[158];
sdg q[156];
h q[156];
tdg q[156];
h q[156];
s q[156];
cz q[159], q[156];
sdg q[156];
h q[156];
s q[156];
h q[156];
s q[156];
cx q[174], q[156];
sdg q[156];
h q[156];
tdg q[156];
h q[156];
s q[156];
tdg q[156];
sdg q[156];
cx q[174], q[156];
tdg q[156];
z q[156];
sdg q[156];
h q[156];
tdg q[156];
h q[156];
s q[156];
cz q[159], q[156];
sdg q[156];
h q[156];
t q[156];
h q[156];
s q[156];
cx q[159], q[158];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[155], q[158]; }
if (c[14]) { x q[174]; }
cx q[159], q[158];
cx q[156], q[157];
h q[156];
cx q[157], q[156];
cz q[156], q[157];
s q[156];
h q[155];
ccx q[41], q[42], q[171];
cx q[171], q[40];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[41], q[42]; }
if (c[11]) { x q[171]; }
cx q[41], q[40];
cx q[42], q[40];
ccx q[43], q[42], q[171];
cx q[171], q[41];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[43], q[42]; }
if (c[11]) { x q[171]; }
cx q[44], q[43];
ccx q[43], q[41], q[171];
cx q[171], q[42];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[43], q[41]; }
if (c[11]) { x q[171]; }
cx q[44], q[43];
ccx q[44], q[42], q[171];
cx q[171], q[41];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[44], q[42]; }
if (c[11]) { x q[171]; }
swap q[43], q[44];
ccx q[6], q[7], q[171];
cx q[171], q[5];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[6], q[7]; }
if (c[11]) { x q[171]; }
cx q[6], q[5];
cx q[7], q[5];
ccx q[8], q[7], q[171];
cx q[171], q[6];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[8], q[7]; }
if (c[11]) { x q[171]; }
cx q[9], q[8];
ccx q[8], q[6], q[171];
cx q[171], q[7];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[8], q[6]; }
if (c[11]) { x q[171]; }
cx q[9], q[8];
ccx q[9], q[7], q[171];
cx q[171], q[6];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[9], q[7]; }
if (c[11]) { x q[171]; }
swap q[8], q[9];
ccx q[4], q[17], q[171];
cx q[171], q[16];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[4], q[17]; }
if (c[11]) { x q[171]; }
cx q[4], q[3];
ccx q[3], q[16], q[171];
cx q[171], q[17];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[3], q[16]; }
if (c[11]) { x q[171]; }
cx q[4], q[3];
ccx q[3], q[17], q[171];
cx q[171], q[16];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[3], q[17]; }
if (c[11]) { x q[171]; }
cx q[0], q[15];
cx q[2], q[1];
ccx q[1], q[16], q[171];
cx q[171], q[15];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[1], q[16]; }
if (c[11]) { x q[171]; }
cx q[2], q[1];
ccx q[2], q[17], q[171];
cx q[171], q[15];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[2], q[17]; }
if (c[11]) { x q[171]; }
cx q[1], q[16];
cx q[2], q[17];
ccx q[4], q[18], q[175];
cx q[175], q[19];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[4], q[18]; }
if (c[15]) { x q[175]; }
cx q[4], q[3];
ccx q[3], q[19], q[175];
cx q[175], q[18];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[3], q[19]; }
if (c[15]) { x q[175]; }
cx q[4], q[3];
ccx q[3], q[18], q[175];
cx q[175], q[19];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[3], q[18]; }
if (c[15]) { x q[175]; }
cx q[3], q[18];
cx q[4], q[19];
ccx q[9], q[17], q[171];
cx q[171], q[16];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[9], q[17]; }
if (c[11]) { x q[171]; }
cx q[9], q[8];
ccx q[8], q[16], q[171];
cx q[171], q[17];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[8], q[16]; }
if (c[11]) { x q[171]; }
cx q[9], q[8];
ccx q[8], q[17], q[171];
cx q[171], q[16];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[8], q[17]; }
if (c[11]) { x q[171]; }
cx q[5], q[15];
cx q[7], q[6];
ccx q[6], q[16], q[175];
cx q[175], q[15];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[6], q[16]; }
if (c[15]) { x q[175]; }
cx q[7], q[6];
ccx q[7], q[17], q[175];
cx q[175], q[15];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[7], q[17]; }
if (c[15]) { x q[175]; }
cx q[6], q[16];
cx q[7], q[17];
ccx q[9], q[18], q[171];
cx q[171], q[19];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[9], q[18]; }
if (c[11]) { x q[171]; }
cx q[9], q[8];
ccx q[8], q[19], q[171];
cx q[171], q[18];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[8], q[19]; }
if (c[11]) { x q[171]; }
cx q[9], q[8];
ccx q[8], q[18], q[171];
cx q[171], q[19];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[8], q[18]; }
if (c[11]) { x q[171]; }
cx q[8], q[18];
cx q[9], q[19];
ccx q[44], q[17], q[175];
cx q[175], q[16];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[44], q[17]; }
if (c[15]) { x q[175]; }
cx q[44], q[43];
ccx q[43], q[16], q[169];
cx q[169], q[17];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[43], q[16]; }
if (c[9]) { x q[169]; }
cx q[44], q[43];
ccx q[43], q[17], q[169];
cx q[169], q[16];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[43], q[17]; }
if (c[9]) { x q[169]; }
cx q[40], q[15];
cx q[42], q[41];
ccx q[41], q[16], q[173];
cx q[173], q[15];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[41], q[16]; }
if (c[13]) { x q[173]; }
cx q[42], q[41];
ccx q[42], q[17], q[173];
cx q[173], q[15];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[42], q[17]; }
if (c[13]) { x q[173]; }
cx q[41], q[16];
cx q[42], q[17];
ccx q[44], q[18], q[171];
cx q[171], q[19];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[44], q[18]; }
if (c[11]) { x q[171]; }
cx q[44], q[43];
ccx q[43], q[19], q[169];
cx q[169], q[18];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[43], q[19]; }
if (c[9]) { x q[169]; }
cx q[44], q[43];
ccx q[43], q[18], q[169];
cx q[169], q[19];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[43], q[18]; }
if (c[9]) { x q[169]; }
cx q[43], q[18];
cx q[44], q[19];
rz(0.11250000000000006) q[15];
cx q[18], q[15];
cx q[16], q[15];
rz(-0.11250000000000004) q[15];
cx q[16], q[15];
cx q[18], q[15];
cx q[18], q[15];
cx q[17], q[15];
rz(-0.11249999999999981) q[15];
cx q[17], q[15];
cx q[18], q[15];
cx q[18], q[15];
cx q[17], q[15];
cx q[16], q[15];
rz(-0.11249999999999993) q[15];
cx q[16], q[15];
cx q[17], q[15];
cx q[18], q[15];
cx q[19], q[15];
rz(-0.3375000000000002) q[15];
cx q[19], q[15];
cx q[19], q[15];
cx q[18], q[15];
cx q[16], q[15];
rz(-0.11250000000000002) q[15];
cx q[16], q[15];
cx q[18], q[15];
cx q[19], q[15];
cx q[19], q[15];
cx q[18], q[15];
cx q[17], q[15];
rz(-0.11249999999999999) q[15];
cx q[17], q[15];
cx q[18], q[15];
cx q[19], q[15];
cx q[19], q[15];
cx q[18], q[15];
cx q[17], q[15];
cx q[16], q[15];
rz(-0.1124999999999999) q[15];
cx q[16], q[15];
cx q[17], q[15];
cx q[18], q[15];
cx q[19], q[15];
ccx q[41], q[42], q[173];
cx q[173], q[40];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[41], q[42]; }
if (c[13]) { x q[173]; }
cx q[41], q[40];
cx q[42], q[40];
ccx q[43], q[42], q[173];
cx q[173], q[41];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[43], q[42]; }
if (c[13]) { x q[173]; }
cx q[44], q[43];
ccx q[43], q[41], q[163];
cx q[163], q[42];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[43], q[41]; }
if (c[3]) { x q[163]; }
cx q[44], q[43];
ccx q[44], q[42], q[163];
cx q[163], q[41];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[44], q[42]; }
if (c[3]) { x q[163]; }
swap q[43], q[44];
ccx q[6], q[7], q[175];
cx q[175], q[5];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[6], q[7]; }
if (c[15]) { x q[175]; }
cx q[6], q[5];
cx q[7], q[5];
ccx q[8], q[7], q[175];
cx q[175], q[6];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[8], q[7]; }
if (c[15]) { x q[175]; }
cx q[9], q[8];
ccx q[8], q[6], q[171];
cx q[171], q[7];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[8], q[6]; }
if (c[11]) { x q[171]; }
cx q[9], q[8];
ccx q[9], q[7], q[171];
cx q[171], q[6];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[9], q[7]; }
if (c[11]) { x q[171]; }
swap q[8], q[9];
ccx q[1], q[2], q[175];
cx q[175], q[0];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[1], q[2]; }
if (c[15]) { x q[175]; }
cx q[1], q[0];
cx q[2], q[0];
ccx q[3], q[2], q[175];
cx q[175], q[1];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[3], q[2]; }
if (c[15]) { x q[175]; }
cx q[4], q[3];
ccx q[3], q[1], q[165];
cx q[165], q[2];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[3], q[1]; }
if (c[5]) { x q[165]; }
cx q[4], q[3];
ccx q[4], q[2], q[165];
cx q[165], q[1];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[4], q[2]; }
if (c[5]) { x q[165]; }
swap q[3], q[4];
ccx q[44], q[17], q[160];
cx q[160], q[16];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[44], q[17]; }
if (c[0]) { x q[160]; }
cx q[44], q[43];
ccx q[43], q[16], q[160];
cx q[160], q[17];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[43], q[16]; }
if (c[0]) { x q[160]; }
cx q[44], q[43];
ccx q[43], q[17], q[160];
cx q[160], q[16];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[43], q[17]; }
if (c[0]) { x q[160]; }
cx q[40], q[15];
cx q[42], q[41];
ccx q[41], q[16], q[162];
cx q[162], q[15];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[41], q[16]; }
if (c[2]) { x q[162]; }
cx q[42], q[41];
ccx q[42], q[17], q[162];
cx q[162], q[15];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[42], q[17]; }
if (c[2]) { x q[162]; }
cx q[41], q[16];
cx q[42], q[17];
ccx q[44], q[18], q[166];
cx q[166], q[19];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[44], q[18]; }
if (c[6]) { x q[166]; }
cx q[44], q[43];
ccx q[43], q[19], q[160];
cx q[160], q[18];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[43], q[19]; }
if (c[0]) { x q[160]; }
cx q[44], q[43];
ccx q[43], q[18], q[160];
cx q[160], q[19];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[43], q[18]; }
if (c[0]) { x q[160]; }
cx q[43], q[18];
cx q[44], q[19];
ccx q[9], q[17], q[162];
cx q[162], q[16];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[9], q[17]; }
if (c[2]) { x q[162]; }
cx q[9], q[8];
ccx q[8], q[16], q[162];
cx q[162], q[17];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[8], q[16]; }
if (c[2]) { x q[162]; }
cx q[9], q[8];
ccx q[8], q[17], q[162];
cx q[162], q[16];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[8], q[17]; }
if (c[2]) { x q[162]; }
cx q[5], q[15];
cx q[7], q[6];
ccx q[6], q[16], q[160];
cx q[160], q[15];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[6], q[16]; }
if (c[0]) { x q[160]; }
cx q[7], q[6];
ccx q[7], q[17], q[160];
cx q[160], q[15];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[7], q[17]; }
if (c[0]) { x q[160]; }
cx q[6], q[16];
cx q[7], q[17];
ccx q[9], q[18], q[166];
cx q[166], q[19];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[9], q[18]; }
if (c[6]) { x q[166]; }
cx q[9], q[8];
ccx q[8], q[19], q[162];
cx q[162], q[18];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[8], q[19]; }
if (c[2]) { x q[162]; }
cx q[9], q[8];
ccx q[8], q[18], q[162];
cx q[162], q[19];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[8], q[18]; }
if (c[2]) { x q[162]; }
cx q[8], q[18];
cx q[9], q[19];
ccx q[4], q[17], q[160];
cx q[160], q[16];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[4], q[17]; }
if (c[0]) { x q[160]; }
cx q[4], q[3];
ccx q[3], q[16], q[160];
cx q[160], q[17];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[3], q[16]; }
if (c[0]) { x q[160]; }
cx q[4], q[3];
ccx q[3], q[17], q[160];
cx q[160], q[16];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[3], q[17]; }
if (c[0]) { x q[160]; }
cx q[0], q[15];
cx q[2], q[1];
ccx q[1], q[16], q[162];
cx q[162], q[15];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[1], q[16]; }
if (c[2]) { x q[162]; }
cx q[2], q[1];
ccx q[2], q[17], q[162];
cx q[162], q[15];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[2], q[17]; }
if (c[2]) { x q[162]; }
cx q[1], q[16];
cx q[2], q[17];
ccx q[4], q[18], q[166];
cx q[166], q[19];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[4], q[18]; }
if (c[6]) { x q[166]; }
cx q[4], q[3];
ccx q[3], q[19], q[160];
cx q[160], q[18];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[3], q[19]; }
if (c[0]) { x q[160]; }
cx q[4], q[3];
ccx q[3], q[18], q[160];
cx q[160], q[19];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[3], q[18]; }
if (c[0]) { x q[160]; }
cx q[3], q[18];
cx q[4], q[19];
ccx q[1], q[2], q[162];
cx q[162], q[0];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[1], q[2]; }
if (c[2]) { x q[162]; }
cx q[1], q[0];
cx q[2], q[0];
ccx q[3], q[2], q[162];
cx q[162], q[1];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[3], q[2]; }
if (c[2]) { x q[162]; }
cx q[4], q[3];
ccx q[3], q[1], q[162];
cx q[162], q[2];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[3], q[1]; }
if (c[2]) { x q[162]; }
cx q[4], q[3];
ccx q[4], q[2], q[162];
cx q[162], q[1];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[4], q[2]; }
if (c[2]) { x q[162]; }
swap q[3], q[4];
ccx q[61], q[62], q[169];
cx q[169], q[60];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[61], q[62]; }
if (c[9]) { x q[169]; }
cx q[61], q[60];
cx q[62], q[60];
ccx q[63], q[62], q[169];
cx q[169], q[61];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[63], q[62]; }
if (c[9]) { x q[169]; }
cx q[64], q[63];
ccx q[63], q[61], q[165];
cx q[165], q[62];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[63], q[61]; }
if (c[5]) { x q[165]; }
cx q[64], q[63];
ccx q[64], q[62], q[165];
cx q[165], q[61];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[64], q[62]; }
if (c[5]) { x q[165]; }
swap q[63], q[64];
ccx q[26], q[27], q[171];
cx q[171], q[25];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[26], q[27]; }
if (c[11]) { x q[171]; }
cx q[26], q[25];
cx q[27], q[25];
ccx q[28], q[27], q[170];
cx q[170], q[26];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[28], q[27]; }
if (c[10]) { x q[170]; }
cx q[29], q[28];
ccx q[28], q[26], q[169];
cx q[169], q[27];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[28], q[26]; }
if (c[9]) { x q[169]; }
cx q[29], q[28];
ccx q[29], q[27], q[169];
cx q[169], q[26];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[29], q[27]; }
if (c[9]) { x q[169]; }
swap q[28], q[29];
ccx q[24], q[37], q[175];
cx q[175], q[36];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[24], q[37]; }
if (c[15]) { x q[175]; }
cx q[24], q[23];
ccx q[23], q[36], q[171];
cx q[171], q[37];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[23], q[36]; }
if (c[11]) { x q[171]; }
cx q[24], q[23];
ccx q[23], q[37], q[170];
cx q[170], q[36];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[23], q[37]; }
if (c[10]) { x q[170]; }
cx q[20], q[35];
cx q[22], q[21];
ccx q[21], q[36], q[171];
cx q[171], q[35];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[21], q[36]; }
if (c[11]) { x q[171]; }
cx q[22], q[21];
ccx q[22], q[37], q[163];
cx q[163], q[35];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[22], q[37]; }
if (c[3]) { x q[163]; }
cx q[21], q[36];
cx q[22], q[37];
ccx q[24], q[38], q[167];
cx q[167], q[39];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[24], q[38]; }
if (c[7]) { x q[167]; }
cx q[24], q[23];
ccx q[23], q[39], q[167];
cx q[167], q[38];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[23], q[39]; }
if (c[7]) { x q[167]; }
cx q[24], q[23];
ccx q[23], q[38], q[165];
cx q[165], q[39];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[23], q[38]; }
if (c[5]) { x q[165]; }
cx q[23], q[38];
cx q[24], q[39];
ccx q[29], q[37], q[163];
cx q[163], q[36];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[29], q[37]; }
if (c[3]) { x q[163]; }
cx q[29], q[28];
ccx q[28], q[36], q[161];
cx q[161], q[37];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[28], q[36]; }
if (c[1]) { x q[161]; }
cx q[29], q[28];
ccx q[28], q[37], q[161];
cx q[161], q[36];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[28], q[37]; }
if (c[1]) { x q[161]; }
cx q[25], q[35];
cx q[27], q[26];
ccx q[26], q[36], q[163];
cx q[163], q[35];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[26], q[36]; }
if (c[3]) { x q[163]; }
cx q[27], q[26];
ccx q[27], q[37], q[163];
cx q[163], q[35];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[27], q[37]; }
if (c[3]) { x q[163]; }
cx q[26], q[36];
cx q[27], q[37];
ccx q[29], q[38], q[165];
cx q[165], q[39];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[29], q[38]; }
if (c[5]) { x q[165]; }
cx q[29], q[28];
ccx q[28], q[39], q[161];
cx q[161], q[38];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[28], q[39]; }
if (c[1]) { x q[161]; }
cx q[29], q[28];
ccx q[28], q[38], q[161];
cx q[161], q[39];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[28], q[38]; }
if (c[1]) { x q[161]; }
cx q[28], q[38];
cx q[29], q[39];
ccx q[64], q[37], q[163];
cx q[163], q[36];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[64], q[37]; }
if (c[3]) { x q[163]; }
cx q[64], q[63];
ccx q[63], q[36], q[163];
cx q[163], q[37];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[63], q[36]; }
if (c[3]) { x q[163]; }
cx q[64], q[63];
ccx q[63], q[37], q[163];
cx q[163], q[36];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[63], q[37]; }
if (c[3]) { x q[163]; }
cx q[60], q[35];
cx q[62], q[61];
ccx q[61], q[36], q[161];
cx q[161], q[35];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[61], q[36]; }
if (c[1]) { x q[161]; }
cx q[62], q[61];
ccx q[62], q[37], q[161];
cx q[161], q[35];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[62], q[37]; }
if (c[1]) { x q[161]; }
cx q[61], q[36];
cx q[62], q[37];
ccx q[64], q[38], q[165];
cx q[165], q[39];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[64], q[38]; }
if (c[5]) { x q[165]; }
cx q[64], q[63];
ccx q[63], q[39], q[163];
cx q[163], q[38];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[63], q[39]; }
if (c[3]) { x q[163]; }
cx q[64], q[63];
ccx q[63], q[38], q[163];
cx q[163], q[39];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[63], q[38]; }
if (c[3]) { x q[163]; }
cx q[63], q[38];
cx q[64], q[39];
rz(0.11250000000000006) q[35];
cx q[38], q[35];
cx q[36], q[35];
rz(-0.11250000000000004) q[35];
cx q[36], q[35];
cx q[38], q[35];
cx q[38], q[35];
cx q[37], q[35];
rz(-0.11249999999999981) q[35];
cx q[37], q[35];
cx q[38], q[35];
cx q[38], q[35];
cx q[37], q[35];
cx q[36], q[35];
rz(-0.11249999999999993) q[35];
cx q[36], q[35];
cx q[37], q[35];
cx q[38], q[35];
cx q[39], q[35];
rz(-0.3375000000000002) q[35];
cx q[39], q[35];
cx q[39], q[35];
cx q[38], q[35];
cx q[36], q[35];
rz(-0.11250000000000002) q[35];
cx q[36], q[35];
cx q[38], q[35];
cx q[39], q[35];
cx q[39], q[35];
cx q[38], q[35];
cx q[37], q[35];
rz(-0.11249999999999999) q[35];
cx q[37], q[35];
cx q[38], q[35];
cx q[39], q[35];
cx q[39], q[35];
cx q[38], q[35];
cx q[37], q[35];
cx q[36], q[35];
rz(-0.1124999999999999) q[35];
cx q[36], q[35];
cx q[37], q[35];
cx q[38], q[35];
cx q[39], q[35];
ccx q[61], q[62], q[161];
cx q[161], q[60];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[61], q[62]; }
if (c[1]) { x q[161]; }
cx q[61], q[60];
cx q[62], q[60];
ccx q[63], q[62], q[161];
cx q[161], q[61];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[63], q[62]; }
if (c[1]) { x q[161]; }
cx q[64], q[63];
ccx q[63], q[61], q[161];
cx q[161], q[62];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[63], q[61]; }
if (c[1]) { x q[161]; }
cx q[64], q[63];
ccx q[64], q[62], q[161];
cx q[161], q[61];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[64], q[62]; }
if (c[1]) { x q[161]; }
swap q[63], q[64];
ccx q[26], q[27], q[167];
cx q[167], q[25];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[26], q[27]; }
if (c[7]) { x q[167]; }
cx q[26], q[25];
cx q[27], q[25];
ccx q[28], q[27], q[167];
cx q[167], q[26];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[28], q[27]; }
if (c[7]) { x q[167]; }
cx q[29], q[28];
ccx q[28], q[26], q[167];
cx q[167], q[27];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[28], q[26]; }
if (c[7]) { x q[167]; }
cx q[29], q[28];
ccx q[29], q[27], q[165];
cx q[165], q[26];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[29], q[27]; }
if (c[5]) { x q[165]; }
swap q[28], q[29];
ccx q[21], q[22], q[169];
cx q[169], q[20];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[21], q[22]; }
if (c[9]) { x q[169]; }
cx q[21], q[20];
cx q[22], q[20];
ccx q[23], q[22], q[169];
cx q[169], q[21];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[23], q[22]; }
if (c[9]) { x q[169]; }
cx q[24], q[23];
ccx q[23], q[21], q[169];
cx q[169], q[22];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[23], q[21]; }
if (c[9]) { x q[169]; }
cx q[24], q[23];
ccx q[24], q[22], q[169];
cx q[169], q[21];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[24], q[22]; }
if (c[9]) { x q[169]; }
swap q[23], q[24];
ccx q[64], q[37], q[160];
cx q[160], q[36];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[64], q[37]; }
if (c[0]) { x q[160]; }
cx q[64], q[63];
ccx q[63], q[36], q[160];
cx q[160], q[37];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[63], q[36]; }
if (c[0]) { x q[160]; }
cx q[64], q[63];
ccx q[63], q[37], q[160];
cx q[160], q[36];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[63], q[37]; }
if (c[0]) { x q[160]; }
cx q[60], q[35];
cx q[62], q[61];
ccx q[61], q[36], q[166];
cx q[166], q[35];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[61], q[36]; }
if (c[6]) { x q[166]; }
cx q[62], q[61];
ccx q[62], q[37], q[162];
cx q[162], q[35];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[62], q[37]; }
if (c[2]) { x q[162]; }
cx q[61], q[36];
cx q[62], q[37];
ccx q[64], q[38], q[164];
cx q[164], q[39];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[64], q[38]; }
if (c[4]) { x q[164]; }
cx q[64], q[63];
ccx q[63], q[39], q[160];
cx q[160], q[38];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[63], q[39]; }
if (c[0]) { x q[160]; }
cx q[64], q[63];
ccx q[63], q[38], q[160];
cx q[160], q[39];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[63], q[38]; }
if (c[0]) { x q[160]; }
cx q[63], q[38];
cx q[64], q[39];
ccx q[29], q[37], q[162];
cx q[162], q[36];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[29], q[37]; }
if (c[2]) { x q[162]; }
cx q[29], q[28];
ccx q[28], q[36], q[162];
cx q[162], q[37];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[28], q[36]; }
if (c[2]) { x q[162]; }
cx q[29], q[28];
ccx q[28], q[37], q[162];
cx q[162], q[36];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[28], q[37]; }
if (c[2]) { x q[162]; }
cx q[25], q[35];
cx q[27], q[26];
ccx q[26], q[36], q[160];
cx q[160], q[35];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[26], q[36]; }
if (c[0]) { x q[160]; }
cx q[27], q[26];
ccx q[27], q[37], q[160];
cx q[160], q[35];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[27], q[37]; }
if (c[0]) { x q[160]; }
cx q[26], q[36];
cx q[27], q[37];
ccx q[29], q[38], q[166];
cx q[166], q[39];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[29], q[38]; }
if (c[6]) { x q[166]; }
cx q[29], q[28];
ccx q[28], q[39], q[162];
cx q[162], q[38];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[28], q[39]; }
if (c[2]) { x q[162]; }
cx q[29], q[28];
ccx q[28], q[38], q[162];
cx q[162], q[39];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[28], q[38]; }
if (c[2]) { x q[162]; }
cx q[28], q[38];
cx q[29], q[39];
ccx q[24], q[37], q[160];
cx q[160], q[36];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[24], q[37]; }
if (c[0]) { x q[160]; }
cx q[24], q[23];
ccx q[23], q[36], q[160];
cx q[160], q[37];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[23], q[36]; }
if (c[0]) { x q[160]; }
cx q[24], q[23];
ccx q[23], q[37], q[160];
cx q[160], q[36];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[23], q[37]; }
if (c[0]) { x q[160]; }
cx q[20], q[35];
cx q[22], q[21];
ccx q[21], q[36], q[162];
cx q[162], q[35];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[21], q[36]; }
if (c[2]) { x q[162]; }
cx q[22], q[21];
ccx q[22], q[37], q[162];
cx q[162], q[35];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[22], q[37]; }
if (c[2]) { x q[162]; }
cx q[21], q[36];
cx q[22], q[37];
ccx q[24], q[38], q[166];
cx q[166], q[39];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[24], q[38]; }
if (c[6]) { x q[166]; }
cx q[24], q[23];
ccx q[23], q[39], q[160];
cx q[160], q[38];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[23], q[39]; }
if (c[0]) { x q[160]; }
cx q[24], q[23];
ccx q[23], q[38], q[160];
cx q[160], q[39];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[23], q[38]; }
if (c[0]) { x q[160]; }
cx q[23], q[38];
cx q[24], q[39];
ccx q[21], q[22], q[162];
cx q[162], q[20];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[21], q[22]; }
if (c[2]) { x q[162]; }
cx q[21], q[20];
cx q[22], q[20];
ccx q[23], q[22], q[162];
cx q[162], q[21];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[23], q[22]; }
if (c[2]) { x q[162]; }
cx q[24], q[23];
ccx q[23], q[21], q[162];
cx q[162], q[22];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[23], q[21]; }
if (c[2]) { x q[162]; }
cx q[24], q[23];
ccx q[24], q[22], q[162];
cx q[162], q[21];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[24], q[22]; }
if (c[2]) { x q[162]; }
swap q[23], q[24];
ccx q[91], q[92], q[175];
cx q[175], q[90];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[91], q[92]; }
if (c[15]) { x q[175]; }
cx q[91], q[90];
cx q[92], q[90];
ccx q[93], q[92], q[175];
cx q[175], q[91];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[93], q[92]; }
if (c[15]) { x q[175]; }
cx q[94], q[93];
ccx q[93], q[91], q[170];
cx q[170], q[92];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[93], q[91]; }
if (c[10]) { x q[170]; }
cx q[94], q[93];
ccx q[94], q[92], q[170];
cx q[170], q[91];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[94], q[92]; }
if (c[10]) { x q[170]; }
swap q[93], q[94];
ccx q[56], q[57], q[173];
cx q[173], q[55];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[56], q[57]; }
if (c[13]) { x q[173]; }
cx q[56], q[55];
cx q[57], q[55];
ccx q[58], q[57], q[173];
cx q[173], q[56];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[58], q[57]; }
if (c[13]) { x q[173]; }
cx q[59], q[58];
ccx q[58], q[56], q[171];
cx q[171], q[57];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[58], q[56]; }
if (c[11]) { x q[171]; }
cx q[59], q[58];
ccx q[59], q[57], q[171];
cx q[171], q[56];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[59], q[57]; }
if (c[11]) { x q[171]; }
swap q[58], q[59];
ccx q[54], q[67], q[175];
cx q[175], q[66];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[54], q[67]; }
if (c[15]) { x q[175]; }
cx q[54], q[53];
ccx q[53], q[66], q[175];
cx q[175], q[67];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[53], q[66]; }
if (c[15]) { x q[175]; }
cx q[54], q[53];
ccx q[53], q[67], q[170];
cx q[170], q[66];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[53], q[67]; }
if (c[10]) { x q[170]; }
cx q[50], q[65];
cx q[52], q[51];
ccx q[51], q[66], q[171];
cx q[171], q[65];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[51], q[66]; }
if (c[11]) { x q[171]; }
cx q[52], q[51];
ccx q[52], q[67], q[171];
cx q[171], q[65];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[52], q[67]; }
if (c[11]) { x q[171]; }
cx q[51], q[66];
cx q[52], q[67];
ccx q[54], q[68], q[175];
cx q[175], q[69];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[54], q[68]; }
if (c[15]) { x q[175]; }
cx q[54], q[53];
ccx q[53], q[69], q[170];
cx q[170], q[68];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[53], q[69]; }
if (c[10]) { x q[170]; }
cx q[54], q[53];
ccx q[53], q[68], q[170];
cx q[170], q[69];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[53], q[68]; }
if (c[10]) { x q[170]; }
cx q[53], q[68];
cx q[54], q[69];
ccx q[59], q[67], q[171];
cx q[171], q[66];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[59], q[67]; }
if (c[11]) { x q[171]; }
cx q[59], q[58];
ccx q[58], q[66], q[169];
cx q[169], q[67];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[58], q[66]; }
if (c[9]) { x q[169]; }
cx q[59], q[58];
ccx q[58], q[67], q[169];
cx q[169], q[66];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[58], q[67]; }
if (c[9]) { x q[169]; }
cx q[55], q[65];
cx q[57], q[56];
ccx q[56], q[66], q[171];
cx q[171], q[65];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[56], q[66]; }
if (c[11]) { x q[171]; }
cx q[57], q[56];
ccx q[57], q[67], q[171];
cx q[171], q[65];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[57], q[67]; }
if (c[11]) { x q[171]; }
cx q[56], q[66];
cx q[57], q[67];
ccx q[59], q[68], q[170];
cx q[170], q[69];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[59], q[68]; }
if (c[10]) { x q[170]; }
cx q[59], q[58];
ccx q[58], q[69], q[169];
cx q[169], q[68];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[58], q[69]; }
if (c[9]) { x q[169]; }
cx q[59], q[58];
ccx q[58], q[68], q[169];
cx q[169], q[69];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[58], q[68]; }
if (c[9]) { x q[169]; }
cx q[58], q[68];
cx q[59], q[69];
ccx q[94], q[67], q[167];
cx q[167], q[66];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[94], q[67]; }
if (c[7]) { x q[167]; }
cx q[94], q[93];
ccx q[93], q[66], q[165];
cx q[165], q[67];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[93], q[66]; }
if (c[5]) { x q[165]; }
cx q[94], q[93];
ccx q[93], q[67], q[163];
cx q[163], q[66];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[93], q[67]; }
if (c[3]) { x q[163]; }
cx q[90], q[65];
cx q[92], q[91];
ccx q[91], q[66], q[165];
cx q[165], q[65];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[91], q[66]; }
if (c[5]) { x q[165]; }
cx q[92], q[91];
ccx q[92], q[67], q[165];
cx q[165], q[65];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[92], q[67]; }
if (c[5]) { x q[165]; }
cx q[91], q[66];
cx q[92], q[67];
ccx q[94], q[68], q[167];
cx q[167], q[69];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[94], q[68]; }
if (c[7]) { x q[167]; }
cx q[94], q[93];
ccx q[93], q[69], q[163];
cx q[163], q[68];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[93], q[69]; }
if (c[3]) { x q[163]; }
cx q[94], q[93];
ccx q[93], q[68], q[163];
cx q[163], q[69];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[93], q[68]; }
if (c[3]) { x q[163]; }
cx q[93], q[68];
cx q[94], q[69];
rz(0.11250000000000006) q[65];
cx q[68], q[65];
cx q[66], q[65];
rz(-0.11250000000000004) q[65];
cx q[66], q[65];
cx q[68], q[65];
cx q[68], q[65];
cx q[67], q[65];
rz(-0.11249999999999981) q[65];
cx q[67], q[65];
cx q[68], q[65];
cx q[68], q[65];
cx q[67], q[65];
cx q[66], q[65];
rz(-0.11249999999999993) q[65];
cx q[66], q[65];
cx q[67], q[65];
cx q[68], q[65];
cx q[69], q[65];
rz(-0.3375000000000002) q[65];
cx q[69], q[65];
cx q[69], q[65];
cx q[68], q[65];
cx q[66], q[65];
rz(-0.11250000000000002) q[65];
cx q[66], q[65];
cx q[68], q[65];
cx q[69], q[65];
cx q[69], q[65];
cx q[68], q[65];
cx q[67], q[65];
rz(-0.11249999999999999) q[65];
cx q[67], q[65];
cx q[68], q[65];
cx q[69], q[65];
cx q[69], q[65];
cx q[68], q[65];
cx q[67], q[65];
cx q[66], q[65];
rz(-0.1124999999999999) q[65];
cx q[66], q[65];
cx q[67], q[65];
cx q[68], q[65];
cx q[69], q[65];
ccx q[91], q[92], q[165];
cx q[165], q[90];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[91], q[92]; }
if (c[5]) { x q[165]; }
cx q[91], q[90];
cx q[92], q[90];
ccx q[93], q[92], q[161];
cx q[161], q[91];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[93], q[92]; }
if (c[1]) { x q[161]; }
cx q[94], q[93];
ccx q[93], q[91], q[161];
cx q[161], q[92];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[93], q[91]; }
if (c[1]) { x q[161]; }
cx q[94], q[93];
ccx q[94], q[92], q[161];
cx q[161], q[91];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[94], q[92]; }
if (c[1]) { x q[161]; }
swap q[93], q[94];
ccx q[56], q[57], q[171];
cx q[171], q[55];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[56], q[57]; }
if (c[11]) { x q[171]; }
cx q[56], q[55];
cx q[57], q[55];
ccx q[58], q[57], q[171];
cx q[171], q[56];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[58], q[57]; }
if (c[11]) { x q[171]; }
cx q[59], q[58];
ccx q[58], q[56], q[171];
cx q[171], q[57];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[58], q[56]; }
if (c[11]) { x q[171]; }
cx q[59], q[58];
ccx q[59], q[57], q[167];
cx q[167], q[56];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[59], q[57]; }
if (c[7]) { x q[167]; }
swap q[58], q[59];
ccx q[51], q[52], q[175];
cx q[175], q[50];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[51], q[52]; }
if (c[15]) { x q[175]; }
cx q[51], q[50];
cx q[52], q[50];
ccx q[53], q[52], q[175];
cx q[175], q[51];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[53], q[52]; }
if (c[15]) { x q[175]; }
cx q[54], q[53];
ccx q[53], q[51], q[175];
cx q[175], q[52];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[53], q[51]; }
if (c[15]) { x q[175]; }
cx q[54], q[53];
ccx q[54], q[52], q[170];
cx q[170], q[51];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[54], q[52]; }
if (c[10]) { x q[170]; }
swap q[53], q[54];
ccx q[94], q[67], q[164];
cx q[164], q[66];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[94], q[67]; }
if (c[4]) { x q[164]; }
cx q[94], q[93];
ccx q[93], q[66], q[164];
cx q[164], q[67];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[93], q[66]; }
if (c[4]) { x q[164]; }
cx q[94], q[93];
ccx q[93], q[67], q[164];
cx q[164], q[66];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[93], q[67]; }
if (c[4]) { x q[164]; }
cx q[90], q[65];
cx q[92], q[91];
ccx q[91], q[66], q[161];
cx q[161], q[65];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[91], q[66]; }
if (c[1]) { x q[161]; }
cx q[92], q[91];
ccx q[92], q[67], q[161];
cx q[161], q[65];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[92], q[67]; }
if (c[1]) { x q[161]; }
cx q[91], q[66];
cx q[92], q[67];
ccx q[94], q[68], q[172];
cx q[172], q[69];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[94], q[68]; }
if (c[12]) { x q[172]; }
cx q[94], q[93];
ccx q[93], q[69], q[164];
cx q[164], q[68];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[93], q[69]; }
if (c[4]) { x q[164]; }
cx q[94], q[93];
ccx q[93], q[68], q[164];
cx q[164], q[69];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[93], q[68]; }
if (c[4]) { x q[164]; }
cx q[93], q[68];
cx q[94], q[69];
ccx q[59], q[67], q[161];
cx q[161], q[66];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[59], q[67]; }
if (c[1]) { x q[161]; }
cx q[59], q[58];
ccx q[58], q[66], q[161];
cx q[161], q[67];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[58], q[66]; }
if (c[1]) { x q[161]; }
cx q[59], q[58];
ccx q[58], q[67], q[161];
cx q[161], q[66];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[58], q[67]; }
if (c[1]) { x q[161]; }
cx q[55], q[65];
cx q[57], q[56];
ccx q[56], q[66], q[164];
cx q[164], q[65];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[56], q[66]; }
if (c[4]) { x q[164]; }
cx q[57], q[56];
ccx q[57], q[67], q[164];
cx q[164], q[65];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[57], q[67]; }
if (c[4]) { x q[164]; }
cx q[56], q[66];
cx q[57], q[67];
ccx q[59], q[68], q[172];
cx q[172], q[69];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[59], q[68]; }
if (c[12]) { x q[172]; }
cx q[59], q[58];
ccx q[58], q[69], q[161];
cx q[161], q[68];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[58], q[69]; }
if (c[1]) { x q[161]; }
cx q[59], q[58];
ccx q[58], q[68], q[161];
cx q[161], q[69];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[58], q[68]; }
if (c[1]) { x q[161]; }
cx q[58], q[68];
cx q[59], q[69];
ccx q[54], q[67], q[164];
cx q[164], q[66];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[54], q[67]; }
if (c[4]) { x q[164]; }
cx q[54], q[53];
ccx q[53], q[66], q[164];
cx q[164], q[67];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[53], q[66]; }
if (c[4]) { x q[164]; }
cx q[54], q[53];
ccx q[53], q[67], q[160];
cx q[160], q[66];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[53], q[67]; }
if (c[0]) { x q[160]; }
cx q[50], q[65];
cx q[52], q[51];
ccx q[51], q[66], q[164];
cx q[164], q[65];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[51], q[66]; }
if (c[4]) { x q[164]; }
cx q[52], q[51];
ccx q[52], q[67], q[164];
cx q[164], q[65];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[52], q[67]; }
if (c[4]) { x q[164]; }
cx q[51], q[66];
cx q[52], q[67];
ccx q[54], q[68], q[161];
cx q[161], q[69];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[54], q[68]; }
if (c[1]) { x q[161]; }
cx q[54], q[53];
ccx q[53], q[69], q[160];
cx q[160], q[68];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[53], q[69]; }
if (c[0]) { x q[160]; }
cx q[54], q[53];
ccx q[53], q[68], q[160];
cx q[160], q[69];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[53], q[68]; }
if (c[0]) { x q[160]; }
cx q[53], q[68];
cx q[54], q[69];
ccx q[51], q[52], q[164];
cx q[164], q[50];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[51], q[52]; }
if (c[4]) { x q[164]; }
cx q[51], q[50];
cx q[52], q[50];
ccx q[53], q[52], q[162];
cx q[162], q[51];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[53], q[52]; }
if (c[2]) { x q[162]; }
cx q[54], q[53];
ccx q[53], q[51], q[162];
cx q[162], q[52];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[53], q[51]; }
if (c[2]) { x q[162]; }
cx q[54], q[53];
ccx q[54], q[52], q[162];
cx q[162], q[51];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[54], q[52]; }
if (c[2]) { x q[162]; }
swap q[53], q[54];
ccx q[111], q[112], q[173];
cx q[173], q[110];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[111], q[112]; }
if (c[13]) { x q[173]; }
cx q[111], q[110];
cx q[112], q[110];
ccx q[113], q[112], q[173];
cx q[173], q[111];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[113], q[112]; }
if (c[13]) { x q[173]; }
cx q[114], q[113];
ccx q[113], q[111], q[173];
cx q[173], q[112];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[113], q[111]; }
if (c[13]) { x q[173]; }
cx q[114], q[113];
ccx q[114], q[112], q[173];
cx q[173], q[111];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[114], q[112]; }
if (c[13]) { x q[173]; }
swap q[113], q[114];
ccx q[76], q[77], q[173];
cx q[173], q[75];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[76], q[77]; }
if (c[13]) { x q[173]; }
cx q[76], q[75];
cx q[77], q[75];
ccx q[78], q[77], q[173];
cx q[173], q[76];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[78], q[77]; }
if (c[13]) { x q[173]; }
cx q[79], q[78];
ccx q[78], q[76], q[173];
cx q[173], q[77];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[78], q[76]; }
if (c[13]) { x q[173]; }
cx q[79], q[78];
ccx q[79], q[77], q[173];
cx q[173], q[76];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[79], q[77]; }
if (c[13]) { x q[173]; }
swap q[78], q[79];
ccx q[74], q[47], q[175];
cx q[175], q[46];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[74], q[47]; }
if (c[15]) { x q[175]; }
cx q[74], q[73];
ccx q[73], q[46], q[170];
cx q[170], q[47];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[73], q[46]; }
if (c[10]) { x q[170]; }
cx q[74], q[73];
ccx q[73], q[47], q[169];
cx q[169], q[46];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[73], q[47]; }
if (c[9]) { x q[169]; }
cx q[70], q[45];
cx q[72], q[71];
ccx q[71], q[46], q[170];
cx q[170], q[45];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[71], q[46]; }
if (c[10]) { x q[170]; }
cx q[72], q[71];
ccx q[72], q[47], q[170];
cx q[170], q[45];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[72], q[47]; }
if (c[10]) { x q[170]; }
cx q[71], q[46];
cx q[72], q[47];
ccx q[74], q[48], q[174];
cx q[174], q[49];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[74], q[48]; }
if (c[14]) { x q[174]; }
cx q[74], q[73];
ccx q[73], q[49], q[169];
cx q[169], q[48];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[73], q[49]; }
if (c[9]) { x q[169]; }
cx q[74], q[73];
ccx q[73], q[48], q[169];
cx q[169], q[49];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[73], q[48]; }
if (c[9]) { x q[169]; }
cx q[73], q[48];
cx q[74], q[49];
ccx q[79], q[47], q[170];
cx q[170], q[46];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[79], q[47]; }
if (c[10]) { x q[170]; }
cx q[79], q[78];
ccx q[78], q[46], q[167];
cx q[167], q[47];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[78], q[46]; }
if (c[7]) { x q[167]; }
cx q[79], q[78];
ccx q[78], q[47], q[163];
cx q[163], q[46];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[78], q[47]; }
if (c[3]) { x q[163]; }
cx q[75], q[45];
cx q[77], q[76];
ccx q[76], q[46], q[165];
cx q[165], q[45];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[76], q[46]; }
if (c[5]) { x q[165]; }
cx q[77], q[76];
ccx q[77], q[47], q[165];
cx q[165], q[45];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[77], q[47]; }
if (c[5]) { x q[165]; }
cx q[76], q[46];
cx q[77], q[47];
ccx q[79], q[48], q[167];
cx q[167], q[49];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[79], q[48]; }
if (c[7]) { x q[167]; }
cx q[79], q[78];
ccx q[78], q[49], q[163];
cx q[163], q[48];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[78], q[49]; }
if (c[3]) { x q[163]; }
cx q[79], q[78];
ccx q[78], q[48], q[163];
cx q[163], q[49];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[78], q[48]; }
if (c[3]) { x q[163]; }
cx q[78], q[48];
cx q[79], q[49];
ccx q[114], q[47], q[165];
cx q[165], q[46];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[114], q[47]; }
if (c[5]) { x q[165]; }
cx q[114], q[113];
ccx q[113], q[46], q[165];
cx q[165], q[47];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[113], q[46]; }
if (c[5]) { x q[165]; }
cx q[114], q[113];
ccx q[113], q[47], q[165];
cx q[165], q[46];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[113], q[47]; }
if (c[5]) { x q[165]; }
cx q[110], q[45];
cx q[112], q[111];
ccx q[111], q[46], q[163];
cx q[163], q[45];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[111], q[46]; }
if (c[3]) { x q[163]; }
cx q[112], q[111];
ccx q[112], q[47], q[163];
cx q[163], q[45];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[112], q[47]; }
if (c[3]) { x q[163]; }
cx q[111], q[46];
cx q[112], q[47];
ccx q[114], q[48], q[168];
cx q[168], q[49];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[114], q[48]; }
if (c[8]) { x q[168]; }
cx q[114], q[113];
ccx q[113], q[49], q[165];
cx q[165], q[48];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[113], q[49]; }
if (c[5]) { x q[165]; }
cx q[114], q[113];
ccx q[113], q[48], q[165];
cx q[165], q[49];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[113], q[48]; }
if (c[5]) { x q[165]; }
cx q[113], q[48];
cx q[114], q[49];
rz(0.11250000000000006) q[45];
cx q[48], q[45];
cx q[46], q[45];
rz(-0.11250000000000004) q[45];
cx q[46], q[45];
cx q[48], q[45];
cx q[48], q[45];
cx q[47], q[45];
rz(-0.11249999999999981) q[45];
cx q[47], q[45];
cx q[48], q[45];
cx q[48], q[45];
cx q[47], q[45];
cx q[46], q[45];
rz(-0.11249999999999993) q[45];
cx q[46], q[45];
cx q[47], q[45];
cx q[48], q[45];
cx q[49], q[45];
rz(-0.3375000000000002) q[45];
cx q[49], q[45];
cx q[49], q[45];
cx q[48], q[45];
cx q[46], q[45];
rz(-0.11250000000000002) q[45];
cx q[46], q[45];
cx q[48], q[45];
cx q[49], q[45];
cx q[49], q[45];
cx q[48], q[45];
cx q[47], q[45];
rz(-0.11249999999999999) q[45];
cx q[47], q[45];
cx q[48], q[45];
cx q[49], q[45];
cx q[49], q[45];
cx q[48], q[45];
cx q[47], q[45];
cx q[46], q[45];
rz(-0.1124999999999999) q[45];
cx q[46], q[45];
cx q[47], q[45];
cx q[48], q[45];
cx q[49], q[45];
ccx q[111], q[112], q[163];
cx q[163], q[110];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[111], q[112]; }
if (c[3]) { x q[163]; }
cx q[111], q[110];
cx q[112], q[110];
ccx q[113], q[112], q[163];
cx q[163], q[111];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[113], q[112]; }
if (c[3]) { x q[163]; }
cx q[114], q[113];
ccx q[113], q[111], q[163];
cx q[163], q[112];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[113], q[111]; }
if (c[3]) { x q[163]; }
cx q[114], q[113];
ccx q[114], q[112], q[163];
cx q[163], q[111];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[114], q[112]; }
if (c[3]) { x q[163]; }
swap q[113], q[114];
ccx q[76], q[77], q[167];
cx q[167], q[75];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[76], q[77]; }
if (c[7]) { x q[167]; }
cx q[76], q[75];
cx q[77], q[75];
ccx q[78], q[77], q[167];
cx q[167], q[76];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[78], q[77]; }
if (c[7]) { x q[167]; }
cx q[79], q[78];
ccx q[78], q[76], q[167];
cx q[167], q[77];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[78], q[76]; }
if (c[7]) { x q[167]; }
cx q[79], q[78];
ccx q[79], q[77], q[167];
cx q[167], q[76];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[79], q[77]; }
if (c[7]) { x q[167]; }
swap q[78], q[79];
ccx q[71], q[72], q[171];
cx q[171], q[70];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[71], q[72]; }
if (c[11]) { x q[171]; }
cx q[71], q[70];
cx q[72], q[70];
ccx q[73], q[72], q[170];
cx q[170], q[71];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[73], q[72]; }
if (c[10]) { x q[170]; }
cx q[74], q[73];
ccx q[73], q[71], q[170];
cx q[170], q[72];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[73], q[71]; }
if (c[10]) { x q[170]; }
cx q[74], q[73];
ccx q[74], q[72], q[170];
cx q[170], q[71];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[74], q[72]; }
if (c[10]) { x q[170]; }
swap q[73], q[74];
ccx q[114], q[47], q[172];
cx q[172], q[46];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[114], q[47]; }
if (c[12]) { x q[172]; }
cx q[114], q[113];
ccx q[113], q[46], q[172];
cx q[172], q[47];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[113], q[46]; }
if (c[12]) { x q[172]; }
cx q[114], q[113];
ccx q[113], q[47], q[172];
cx q[172], q[46];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[113], q[47]; }
if (c[12]) { x q[172]; }
cx q[110], q[45];
cx q[112], q[111];
ccx q[111], q[46], q[166];
cx q[166], q[45];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[111], q[46]; }
if (c[6]) { x q[166]; }
cx q[112], q[111];
ccx q[112], q[47], q[166];
cx q[166], q[45];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[112], q[47]; }
if (c[6]) { x q[166]; }
cx q[111], q[46];
cx q[112], q[47];
ccx q[114], q[48], q[163];
cx q[163], q[49];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[114], q[48]; }
if (c[3]) { x q[163]; }
cx q[114], q[113];
ccx q[113], q[49], q[163];
cx q[163], q[48];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[113], q[49]; }
if (c[3]) { x q[163]; }
cx q[114], q[113];
ccx q[113], q[48], q[163];
cx q[163], q[49];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[113], q[48]; }
if (c[3]) { x q[163]; }
cx q[113], q[48];
cx q[114], q[49];
ccx q[79], q[47], q[161];
cx q[161], q[46];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[79], q[47]; }
if (c[1]) { x q[161]; }
cx q[79], q[78];
ccx q[78], q[46], q[161];
cx q[161], q[47];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[78], q[46]; }
if (c[1]) { x q[161]; }
cx q[79], q[78];
ccx q[78], q[47], q[160];
cx q[160], q[46];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[78], q[47]; }
if (c[0]) { x q[160]; }
cx q[75], q[45];
cx q[77], q[76];
ccx q[76], q[46], q[164];
cx q[164], q[45];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[76], q[46]; }
if (c[4]) { x q[164]; }
cx q[77], q[76];
ccx q[77], q[47], q[164];
cx q[164], q[45];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[77], q[47]; }
if (c[4]) { x q[164]; }
cx q[76], q[46];
cx q[77], q[47];
ccx q[79], q[48], q[161];
cx q[161], q[49];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[79], q[48]; }
if (c[1]) { x q[161]; }
cx q[79], q[78];
ccx q[78], q[49], q[160];
cx q[160], q[48];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[78], q[49]; }
if (c[0]) { x q[160]; }
cx q[79], q[78];
ccx q[78], q[48], q[160];
cx q[160], q[49];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[78], q[48]; }
if (c[0]) { x q[160]; }
cx q[78], q[48];
cx q[79], q[49];
ccx q[74], q[47], q[164];
cx q[164], q[46];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[74], q[47]; }
if (c[4]) { x q[164]; }
cx q[74], q[73];
ccx q[73], q[46], q[162];
cx q[162], q[47];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[73], q[46]; }
if (c[2]) { x q[162]; }
cx q[74], q[73];
ccx q[73], q[47], q[162];
cx q[162], q[46];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[73], q[47]; }
if (c[2]) { x q[162]; }
cx q[70], q[45];
cx q[72], q[71];
ccx q[71], q[46], q[164];
cx q[164], q[45];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[71], q[46]; }
if (c[4]) { x q[164]; }
cx q[72], q[71];
ccx q[72], q[47], q[164];
cx q[164], q[45];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[72], q[47]; }
if (c[4]) { x q[164]; }
cx q[71], q[46];
cx q[72], q[47];
ccx q[74], q[48], q[160];
cx q[160], q[49];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[74], q[48]; }
if (c[0]) { x q[160]; }
cx q[74], q[73];
ccx q[73], q[49], q[160];
cx q[160], q[48];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[73], q[49]; }
if (c[0]) { x q[160]; }
cx q[74], q[73];
ccx q[73], q[48], q[160];
cx q[160], q[49];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[73], q[48]; }
if (c[0]) { x q[160]; }
cx q[73], q[48];
cx q[74], q[49];
ccx q[71], q[72], q[164];
cx q[164], q[70];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[71], q[72]; }
if (c[4]) { x q[164]; }
cx q[71], q[70];
cx q[72], q[70];
ccx q[73], q[72], q[164];
cx q[164], q[71];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[73], q[72]; }
if (c[4]) { x q[164]; }
cx q[74], q[73];
ccx q[73], q[71], q[164];
cx q[164], q[72];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[73], q[71]; }
if (c[4]) { x q[164]; }
cx q[74], q[73];
ccx q[74], q[72], q[164];
cx q[164], q[71];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[74], q[72]; }
if (c[4]) { x q[164]; }
swap q[73], q[74];
ccx q[121], q[122], q[165];
cx q[165], q[120];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[121], q[122]; }
if (c[5]) { x q[165]; }
cx q[121], q[120];
cx q[122], q[120];
ccx q[123], q[122], q[165];
cx q[165], q[121];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[123], q[122]; }
if (c[5]) { x q[165]; }
cx q[124], q[123];
ccx q[123], q[121], q[165];
cx q[165], q[122];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[123], q[121]; }
if (c[5]) { x q[165]; }
cx q[124], q[123];
ccx q[124], q[122], q[165];
cx q[165], q[121];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[124], q[122]; }
if (c[5]) { x q[165]; }
swap q[123], q[124];
ccx q[86], q[87], q[173];
cx q[173], q[85];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[86], q[87]; }
if (c[13]) { x q[173]; }
cx q[86], q[85];
cx q[87], q[85];
ccx q[88], q[87], q[173];
cx q[173], q[86];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[88], q[87]; }
if (c[13]) { x q[173]; }
cx q[89], q[88];
ccx q[88], q[86], q[173];
cx q[173], q[87];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[88], q[86]; }
if (c[13]) { x q[173]; }
cx q[89], q[88];
ccx q[89], q[87], q[173];
cx q[173], q[86];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[89], q[87]; }
if (c[13]) { x q[173]; }
swap q[88], q[89];
ccx q[84], q[97], q[175];
cx q[175], q[96];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[84], q[97]; }
if (c[15]) { x q[175]; }
cx q[84], q[83];
ccx q[83], q[96], q[175];
cx q[175], q[97];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[83], q[96]; }
if (c[15]) { x q[175]; }
cx q[84], q[83];
ccx q[83], q[97], q[174];
cx q[174], q[96];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[83], q[97]; }
if (c[14]) { x q[174]; }
cx q[80], q[95];
cx q[82], q[81];
ccx q[81], q[96], q[175];
cx q[175], q[95];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[81], q[96]; }
if (c[15]) { x q[175]; }
cx q[82], q[81];
ccx q[82], q[97], q[175];
cx q[175], q[95];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[82], q[97]; }
if (c[15]) { x q[175]; }
cx q[81], q[96];
cx q[82], q[97];
ccx q[84], q[98], q[174];
cx q[174], q[99];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[84], q[98]; }
if (c[14]) { x q[174]; }
cx q[84], q[83];
ccx q[83], q[99], q[169];
cx q[169], q[98];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[83], q[99]; }
if (c[9]) { x q[169]; }
cx q[84], q[83];
ccx q[83], q[98], q[169];
cx q[169], q[99];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[83], q[98]; }
if (c[9]) { x q[169]; }
cx q[83], q[98];
cx q[84], q[99];
ccx q[89], q[97], q[171];
cx q[171], q[96];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[89], q[97]; }
if (c[11]) { x q[171]; }
cx q[89], q[88];
ccx q[88], q[96], q[171];
cx q[171], q[97];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[88], q[96]; }
if (c[11]) { x q[171]; }
cx q[89], q[88];
ccx q[88], q[97], q[171];
cx q[171], q[96];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[88], q[97]; }
if (c[11]) { x q[171]; }
cx q[85], q[95];
cx q[87], q[86];
ccx q[86], q[96], q[169];
cx q[169], q[95];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[86], q[96]; }
if (c[9]) { x q[169]; }
cx q[87], q[86];
ccx q[87], q[97], q[169];
cx q[169], q[95];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[87], q[97]; }
if (c[9]) { x q[169]; }
cx q[86], q[96];
cx q[87], q[97];
ccx q[89], q[98], q[175];
cx q[175], q[99];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[89], q[98]; }
if (c[15]) { x q[175]; }
cx q[89], q[88];
ccx q[88], q[99], q[170];
cx q[170], q[98];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[88], q[99]; }
if (c[10]) { x q[170]; }
cx q[89], q[88];
ccx q[88], q[98], q[170];
cx q[170], q[99];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[88], q[98]; }
if (c[10]) { x q[170]; }
cx q[88], q[98];
cx q[89], q[99];
ccx q[124], q[97], q[165];
cx q[165], q[96];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[124], q[97]; }
if (c[5]) { x q[165]; }
cx q[124], q[123];
ccx q[123], q[96], q[165];
cx q[165], q[97];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[123], q[96]; }
if (c[5]) { x q[165]; }
cx q[124], q[123];
ccx q[123], q[97], q[165];
cx q[165], q[96];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[123], q[97]; }
if (c[5]) { x q[165]; }
cx q[120], q[95];
cx q[122], q[121];
ccx q[121], q[96], q[167];
cx q[167], q[95];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[121], q[96]; }
if (c[7]) { x q[167]; }
cx q[122], q[121];
ccx q[122], q[97], q[167];
cx q[167], q[95];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[122], q[97]; }
if (c[7]) { x q[167]; }
cx q[121], q[96];
cx q[122], q[97];
ccx q[124], q[98], q[168];
cx q[168], q[99];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[124], q[98]; }
if (c[8]) { x q[168]; }
cx q[124], q[123];
ccx q[123], q[99], q[165];
cx q[165], q[98];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[123], q[99]; }
if (c[5]) { x q[165]; }
cx q[124], q[123];
ccx q[123], q[98], q[165];
cx q[165], q[99];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[123], q[98]; }
if (c[5]) { x q[165]; }
cx q[123], q[98];
cx q[124], q[99];
rz(0.11250000000000006) q[95];
cx q[98], q[95];
cx q[96], q[95];
rz(-0.11250000000000004) q[95];
cx q[96], q[95];
cx q[98], q[95];
cx q[98], q[95];
cx q[97], q[95];
rz(-0.11249999999999981) q[95];
cx q[97], q[95];
cx q[98], q[95];
cx q[98], q[95];
cx q[97], q[95];
cx q[96], q[95];
rz(-0.11249999999999993) q[95];
cx q[96], q[95];
cx q[97], q[95];
cx q[98], q[95];
cx q[99], q[95];
rz(-0.3375000000000002) q[95];
cx q[99], q[95];
cx q[99], q[95];
cx q[98], q[95];
cx q[96], q[95];
rz(-0.11250000000000002) q[95];
cx q[96], q[95];
cx q[98], q[95];
cx q[99], q[95];
cx q[99], q[95];
cx q[98], q[95];
cx q[97], q[95];
rz(-0.11249999999999999) q[95];
cx q[97], q[95];
cx q[98], q[95];
cx q[99], q[95];
cx q[99], q[95];
cx q[98], q[95];
cx q[97], q[95];
cx q[96], q[95];
rz(-0.1124999999999999) q[95];
cx q[96], q[95];
cx q[97], q[95];
cx q[98], q[95];
cx q[99], q[95];
ccx q[121], q[122], q[167];
cx q[167], q[120];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[121], q[122]; }
if (c[7]) { x q[167]; }
cx q[121], q[120];
cx q[122], q[120];
ccx q[123], q[122], q[167];
cx q[167], q[121];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[123], q[122]; }
if (c[7]) { x q[167]; }
cx q[124], q[123];
ccx q[123], q[121], q[167];
cx q[167], q[122];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[123], q[121]; }
if (c[7]) { x q[167]; }
cx q[124], q[123];
ccx q[124], q[122], q[167];
cx q[167], q[121];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[124], q[122]; }
if (c[7]) { x q[167]; }
swap q[123], q[124];
ccx q[86], q[87], q[169];
cx q[169], q[85];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[86], q[87]; }
if (c[9]) { x q[169]; }
cx q[86], q[85];
cx q[87], q[85];
ccx q[88], q[87], q[169];
cx q[169], q[86];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[88], q[87]; }
if (c[9]) { x q[169]; }
cx q[89], q[88];
ccx q[88], q[86], q[169];
cx q[169], q[87];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[88], q[86]; }
if (c[9]) { x q[169]; }
cx q[89], q[88];
ccx q[89], q[87], q[169];
cx q[169], q[86];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[89], q[87]; }
if (c[9]) { x q[169]; }
swap q[88], q[89];
ccx q[81], q[82], q[173];
cx q[173], q[80];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[81], q[82]; }
if (c[13]) { x q[173]; }
cx q[81], q[80];
cx q[82], q[80];
ccx q[83], q[82], q[173];
cx q[173], q[81];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[83], q[82]; }
if (c[13]) { x q[173]; }
cx q[84], q[83];
ccx q[83], q[81], q[173];
cx q[173], q[82];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[83], q[81]; }
if (c[13]) { x q[173]; }
cx q[84], q[83];
ccx q[84], q[82], q[173];
cx q[173], q[81];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[84], q[82]; }
if (c[13]) { x q[173]; }
swap q[83], q[84];
ccx q[124], q[97], q[160];
cx q[160], q[96];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[124], q[97]; }
if (c[0]) { x q[160]; }
cx q[124], q[123];
ccx q[123], q[96], q[160];
cx q[160], q[97];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[123], q[96]; }
if (c[0]) { x q[160]; }
cx q[124], q[123];
ccx q[123], q[97], q[160];
cx q[160], q[96];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[123], q[97]; }
if (c[0]) { x q[160]; }
cx q[120], q[95];
cx q[122], q[121];
ccx q[121], q[96], q[162];
cx q[162], q[95];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[121], q[96]; }
if (c[2]) { x q[162]; }
cx q[122], q[121];
ccx q[122], q[97], q[162];
cx q[162], q[95];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[122], q[97]; }
if (c[2]) { x q[162]; }
cx q[121], q[96];
cx q[122], q[97];
ccx q[124], q[98], q[161];
cx q[161], q[99];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[124], q[98]; }
if (c[1]) { x q[161]; }
cx q[124], q[123];
ccx q[123], q[99], q[160];
cx q[160], q[98];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[123], q[99]; }
if (c[0]) { x q[160]; }
cx q[124], q[123];
ccx q[123], q[98], q[160];
cx q[160], q[99];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[123], q[98]; }
if (c[0]) { x q[160]; }
cx q[123], q[98];
cx q[124], q[99];
ccx q[89], q[97], q[162];
cx q[162], q[96];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[89], q[97]; }
if (c[2]) { x q[162]; }
cx q[89], q[88];
ccx q[88], q[96], q[162];
cx q[162], q[97];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[88], q[96]; }
if (c[2]) { x q[162]; }
cx q[89], q[88];
ccx q[88], q[97], q[162];
cx q[162], q[96];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[88], q[97]; }
if (c[2]) { x q[162]; }
cx q[85], q[95];
cx q[87], q[86];
ccx q[86], q[96], q[160];
cx q[160], q[95];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[86], q[96]; }
if (c[0]) { x q[160]; }
cx q[87], q[86];
ccx q[87], q[97], q[160];
cx q[160], q[95];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[87], q[97]; }
if (c[0]) { x q[160]; }
cx q[86], q[96];
cx q[87], q[97];
ccx q[89], q[98], q[161];
cx q[161], q[99];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[89], q[98]; }
if (c[1]) { x q[161]; }
cx q[89], q[88];
ccx q[88], q[99], q[161];
cx q[161], q[98];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[88], q[99]; }
if (c[1]) { x q[161]; }
cx q[89], q[88];
ccx q[88], q[98], q[161];
cx q[161], q[99];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[88], q[98]; }
if (c[1]) { x q[161]; }
cx q[88], q[98];
cx q[89], q[99];
ccx q[84], q[97], q[160];
cx q[160], q[96];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[84], q[97]; }
if (c[0]) { x q[160]; }
cx q[84], q[83];
ccx q[83], q[96], q[160];
cx q[160], q[97];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[83], q[96]; }
if (c[0]) { x q[160]; }
cx q[84], q[83];
ccx q[83], q[97], q[160];
cx q[160], q[96];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[83], q[97]; }
if (c[0]) { x q[160]; }
cx q[80], q[95];
cx q[82], q[81];
ccx q[81], q[96], q[161];
cx q[161], q[95];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[81], q[96]; }
if (c[1]) { x q[161]; }
cx q[82], q[81];
ccx q[82], q[97], q[161];
cx q[161], q[95];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[82], q[97]; }
if (c[1]) { x q[161]; }
cx q[81], q[96];
cx q[82], q[97];
ccx q[84], q[98], q[162];
cx q[162], q[99];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[84], q[98]; }
if (c[2]) { x q[162]; }
cx q[84], q[83];
ccx q[83], q[99], q[160];
cx q[160], q[98];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[83], q[99]; }
if (c[0]) { x q[160]; }
cx q[84], q[83];
ccx q[83], q[98], q[160];
cx q[160], q[99];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[83], q[98]; }
if (c[0]) { x q[160]; }
cx q[83], q[98];
cx q[84], q[99];
ccx q[81], q[82], q[161];
cx q[161], q[80];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[81], q[82]; }
if (c[1]) { x q[161]; }
cx q[81], q[80];
cx q[82], q[80];
ccx q[83], q[82], q[161];
cx q[161], q[81];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[83], q[82]; }
if (c[1]) { x q[161]; }
cx q[84], q[83];
ccx q[83], q[81], q[161];
cx q[161], q[82];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[83], q[81]; }
if (c[1]) { x q[161]; }
cx q[84], q[83];
ccx q[84], q[82], q[161];
cx q[161], q[81];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[84], q[82]; }
if (c[1]) { x q[161]; }
swap q[83], q[84];
ccx q[141], q[142], q[173];
cx q[173], q[140];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[141], q[142]; }
if (c[13]) { x q[173]; }
cx q[141], q[140];
cx q[142], q[140];
ccx q[143], q[142], q[173];
cx q[173], q[141];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[143], q[142]; }
if (c[13]) { x q[173]; }
cx q[144], q[143];
ccx q[143], q[141], q[173];
cx q[173], q[142];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[143], q[141]; }
if (c[13]) { x q[173]; }
cx q[144], q[143];
ccx q[144], q[142], q[173];
cx q[173], q[141];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[144], q[142]; }
if (c[13]) { x q[173]; }
swap q[143], q[144];
ccx q[106], q[107], q[174];
cx q[174], q[105];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[106], q[107]; }
if (c[14]) { x q[174]; }
cx q[106], q[105];
cx q[107], q[105];
ccx q[108], q[107], q[174];
cx q[174], q[106];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[108], q[107]; }
if (c[14]) { x q[174]; }
cx q[109], q[108];
ccx q[108], q[106], q[174];
cx q[174], q[107];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[108], q[106]; }
if (c[14]) { x q[174]; }
cx q[109], q[108];
ccx q[109], q[107], q[174];
cx q[174], q[106];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[109], q[107]; }
if (c[14]) { x q[174]; }
swap q[108], q[109];
ccx q[104], q[117], q[171];
cx q[171], q[116];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[104], q[117]; }
if (c[11]) { x q[171]; }
cx q[104], q[103];
ccx q[103], q[116], q[171];
cx q[171], q[117];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[103], q[116]; }
if (c[11]) { x q[171]; }
cx q[104], q[103];
ccx q[103], q[117], q[170];
cx q[170], q[116];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[103], q[117]; }
if (c[10]) { x q[170]; }
cx q[100], q[115];
cx q[102], q[101];
ccx q[101], q[116], q[171];
cx q[171], q[115];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[101], q[116]; }
if (c[11]) { x q[171]; }
cx q[102], q[101];
ccx q[102], q[117], q[171];
cx q[171], q[115];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[102], q[117]; }
if (c[11]) { x q[171]; }
cx q[101], q[116];
cx q[102], q[117];
ccx q[104], q[118], q[174];
cx q[174], q[119];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[104], q[118]; }
if (c[14]) { x q[174]; }
cx q[104], q[103];
ccx q[103], q[119], q[170];
cx q[170], q[118];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[103], q[119]; }
if (c[10]) { x q[170]; }
cx q[104], q[103];
ccx q[103], q[118], q[170];
cx q[170], q[119];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[103], q[118]; }
if (c[10]) { x q[170]; }
cx q[103], q[118];
cx q[104], q[119];
ccx q[109], q[117], q[171];
cx q[171], q[116];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[109], q[117]; }
if (c[11]) { x q[171]; }
cx q[109], q[108];
ccx q[108], q[116], q[169];
cx q[169], q[117];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[108], q[116]; }
if (c[9]) { x q[169]; }
cx q[109], q[108];
ccx q[108], q[117], q[169];
cx q[169], q[116];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[108], q[117]; }
if (c[9]) { x q[169]; }
cx q[105], q[115];
cx q[107], q[106];
ccx q[106], q[116], q[171];
cx q[171], q[115];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[106], q[116]; }
if (c[11]) { x q[171]; }
cx q[107], q[106];
ccx q[107], q[117], q[171];
cx q[171], q[115];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[107], q[117]; }
if (c[11]) { x q[171]; }
cx q[106], q[116];
cx q[107], q[117];
ccx q[109], q[118], q[173];
cx q[173], q[119];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[109], q[118]; }
if (c[13]) { x q[173]; }
cx q[109], q[108];
ccx q[108], q[119], q[169];
cx q[169], q[118];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[108], q[119]; }
if (c[9]) { x q[169]; }
cx q[109], q[108];
ccx q[108], q[118], q[169];
cx q[169], q[119];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[108], q[118]; }
if (c[9]) { x q[169]; }
cx q[108], q[118];
cx q[109], q[119];
ccx q[144], q[117], q[171];
cx q[171], q[116];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[144], q[117]; }
if (c[11]) { x q[171]; }
cx q[144], q[143];
ccx q[143], q[116], q[171];
cx q[171], q[117];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[143], q[116]; }
if (c[11]) { x q[171]; }
cx q[144], q[143];
ccx q[143], q[117], q[171];
cx q[171], q[116];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[143], q[117]; }
if (c[11]) { x q[171]; }
cx q[140], q[115];
cx q[142], q[141];
ccx q[141], q[116], q[169];
cx q[169], q[115];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[141], q[116]; }
if (c[9]) { x q[169]; }
cx q[142], q[141];
ccx q[142], q[117], q[169];
cx q[169], q[115];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[142], q[117]; }
if (c[9]) { x q[169]; }
cx q[141], q[116];
cx q[142], q[117];
ccx q[144], q[118], q[173];
cx q[173], q[119];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[144], q[118]; }
if (c[13]) { x q[173]; }
cx q[144], q[143];
ccx q[143], q[119], q[171];
cx q[171], q[118];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[143], q[119]; }
if (c[11]) { x q[171]; }
cx q[144], q[143];
ccx q[143], q[118], q[171];
cx q[171], q[119];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[143], q[118]; }
if (c[11]) { x q[171]; }
cx q[143], q[118];
cx q[144], q[119];
rz(0.11250000000000006) q[115];
cx q[118], q[115];
cx q[116], q[115];
rz(-0.11250000000000004) q[115];
cx q[116], q[115];
cx q[118], q[115];
cx q[118], q[115];
cx q[117], q[115];
rz(-0.11249999999999981) q[115];
cx q[117], q[115];
cx q[118], q[115];
cx q[118], q[115];
cx q[117], q[115];
cx q[116], q[115];
rz(-0.11249999999999993) q[115];
cx q[116], q[115];
cx q[117], q[115];
cx q[118], q[115];
cx q[119], q[115];
rz(-0.3375000000000002) q[115];
cx q[119], q[115];
cx q[119], q[115];
cx q[118], q[115];
cx q[116], q[115];
rz(-0.11250000000000002) q[115];
cx q[116], q[115];
cx q[118], q[115];
cx q[119], q[115];
cx q[119], q[115];
cx q[118], q[115];
cx q[117], q[115];
rz(-0.11249999999999999) q[115];
cx q[117], q[115];
cx q[118], q[115];
cx q[119], q[115];
cx q[119], q[115];
cx q[118], q[115];
cx q[117], q[115];
cx q[116], q[115];
rz(-0.1124999999999999) q[115];
cx q[116], q[115];
cx q[117], q[115];
cx q[118], q[115];
cx q[119], q[115];
ccx q[141], q[142], q[169];
cx q[169], q[140];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[141], q[142]; }
if (c[9]) { x q[169]; }
cx q[141], q[140];
cx q[142], q[140];
ccx q[143], q[142], q[169];
cx q[169], q[141];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[143], q[142]; }
if (c[9]) { x q[169]; }
cx q[144], q[143];
ccx q[143], q[141], q[169];
cx q[169], q[142];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[143], q[141]; }
if (c[9]) { x q[169]; }
cx q[144], q[143];
ccx q[144], q[142], q[169];
cx q[169], q[141];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[144], q[142]; }
if (c[9]) { x q[169]; }
swap q[143], q[144];
ccx q[106], q[107], q[170];
cx q[170], q[105];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[106], q[107]; }
if (c[10]) { x q[170]; }
cx q[106], q[105];
cx q[107], q[105];
ccx q[108], q[107], q[170];
cx q[170], q[106];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[108], q[107]; }
if (c[10]) { x q[170]; }
cx q[109], q[108];
ccx q[108], q[106], q[170];
cx q[170], q[107];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[108], q[106]; }
if (c[10]) { x q[170]; }
cx q[109], q[108];
ccx q[109], q[107], q[170];
cx q[170], q[106];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[109], q[107]; }
if (c[10]) { x q[170]; }
swap q[108], q[109];
ccx q[101], q[102], q[174];
cx q[174], q[100];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[101], q[102]; }
if (c[14]) { x q[174]; }
cx q[101], q[100];
cx q[102], q[100];
ccx q[103], q[102], q[174];
cx q[174], q[101];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[103], q[102]; }
if (c[14]) { x q[174]; }
cx q[104], q[103];
ccx q[103], q[101], q[174];
cx q[174], q[102];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[103], q[101]; }
if (c[14]) { x q[174]; }
cx q[104], q[103];
ccx q[104], q[102], q[174];
cx q[174], q[101];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[104], q[102]; }
if (c[14]) { x q[174]; }
swap q[103], q[104];
ccx q[144], q[117], q[163];
cx q[163], q[116];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[144], q[117]; }
if (c[3]) { x q[163]; }
cx q[144], q[143];
ccx q[143], q[116], q[163];
cx q[163], q[117];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[143], q[116]; }
if (c[3]) { x q[163]; }
cx q[144], q[143];
ccx q[143], q[117], q[163];
cx q[163], q[116];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[143], q[117]; }
if (c[3]) { x q[163]; }
cx q[140], q[115];
cx q[142], q[141];
ccx q[141], q[116], q[166];
cx q[166], q[115];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[141], q[116]; }
if (c[6]) { x q[166]; }
cx q[142], q[141];
ccx q[142], q[117], q[166];
cx q[166], q[115];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[142], q[117]; }
if (c[6]) { x q[166]; }
cx q[141], q[116];
cx q[142], q[117];
ccx q[144], q[118], q[172];
cx q[172], q[119];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[144], q[118]; }
if (c[12]) { x q[172]; }
cx q[144], q[143];
ccx q[143], q[119], q[163];
cx q[163], q[118];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[143], q[119]; }
if (c[3]) { x q[163]; }
cx q[144], q[143];
ccx q[143], q[118], q[163];
cx q[163], q[119];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[143], q[118]; }
if (c[3]) { x q[163]; }
cx q[143], q[118];
cx q[144], q[119];
ccx q[109], q[117], q[166];
cx q[166], q[116];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[109], q[117]; }
if (c[6]) { x q[166]; }
cx q[109], q[108];
ccx q[108], q[116], q[166];
cx q[166], q[117];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[108], q[116]; }
if (c[6]) { x q[166]; }
cx q[109], q[108];
ccx q[108], q[117], q[166];
cx q[166], q[116];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[108], q[117]; }
if (c[6]) { x q[166]; }
cx q[105], q[115];
cx q[107], q[106];
ccx q[106], q[116], q[163];
cx q[163], q[115];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[106], q[116]; }
if (c[3]) { x q[163]; }
cx q[107], q[106];
ccx q[107], q[117], q[163];
cx q[163], q[115];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[107], q[117]; }
if (c[3]) { x q[163]; }
cx q[106], q[116];
cx q[107], q[117];
ccx q[109], q[118], q[172];
cx q[172], q[119];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[109], q[118]; }
if (c[12]) { x q[172]; }
cx q[109], q[108];
ccx q[108], q[119], q[166];
cx q[166], q[118];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[108], q[119]; }
if (c[6]) { x q[166]; }
cx q[109], q[108];
ccx q[108], q[118], q[166];
cx q[166], q[119];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[108], q[118]; }
if (c[6]) { x q[166]; }
cx q[108], q[118];
cx q[109], q[119];
ccx q[104], q[117], q[163];
cx q[163], q[116];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[104], q[117]; }
if (c[3]) { x q[163]; }
cx q[104], q[103];
ccx q[103], q[116], q[163];
cx q[163], q[117];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[103], q[116]; }
if (c[3]) { x q[163]; }
cx q[104], q[103];
ccx q[103], q[117], q[163];
cx q[163], q[116];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[103], q[117]; }
if (c[3]) { x q[163]; }
cx q[100], q[115];
cx q[102], q[101];
ccx q[101], q[116], q[166];
cx q[166], q[115];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[101], q[116]; }
if (c[6]) { x q[166]; }
cx q[102], q[101];
ccx q[102], q[117], q[166];
cx q[166], q[115];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[102], q[117]; }
if (c[6]) { x q[166]; }
cx q[101], q[116];
cx q[102], q[117];
ccx q[104], q[118], q[164];
cx q[164], q[119];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[104], q[118]; }
if (c[4]) { x q[164]; }
cx q[104], q[103];
ccx q[103], q[119], q[163];
cx q[163], q[118];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[103], q[119]; }
if (c[3]) { x q[163]; }
cx q[104], q[103];
ccx q[103], q[118], q[163];
cx q[163], q[119];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[103], q[118]; }
if (c[3]) { x q[163]; }
cx q[103], q[118];
cx q[104], q[119];
ccx q[101], q[102], q[166];
cx q[166], q[100];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[101], q[102]; }
if (c[6]) { x q[166]; }
cx q[101], q[100];
cx q[102], q[100];
ccx q[103], q[102], q[166];
cx q[166], q[101];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[103], q[102]; }
if (c[6]) { x q[166]; }
cx q[104], q[103];
ccx q[103], q[101], q[166];
cx q[166], q[102];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[103], q[101]; }
if (c[6]) { x q[166]; }
cx q[104], q[103];
ccx q[104], q[102], q[166];
cx q[166], q[101];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[104], q[102]; }
if (c[6]) { x q[166]; }
swap q[103], q[104];
ccx q[11], q[12], q[175];
cx q[175], q[10];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[11], q[12]; }
if (c[15]) { x q[175]; }
cx q[11], q[10];
cx q[12], q[10];
ccx q[13], q[12], q[175];
cx q[175], q[11];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[13], q[12]; }
if (c[15]) { x q[175]; }
cx q[14], q[13];
ccx q[13], q[11], q[175];
cx q[175], q[12];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[13], q[11]; }
if (c[15]) { x q[175]; }
cx q[14], q[13];
ccx q[14], q[12], q[175];
cx q[175], q[11];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[14], q[12]; }
if (c[15]) { x q[175]; }
swap q[13], q[14];
ccx q[136], q[137], q[175];
cx q[175], q[135];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[136], q[137]; }
if (c[15]) { x q[175]; }
cx q[136], q[135];
cx q[137], q[135];
ccx q[138], q[137], q[175];
cx q[175], q[136];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[138], q[137]; }
if (c[15]) { x q[175]; }
cx q[139], q[138];
ccx q[138], q[136], q[175];
cx q[175], q[137];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[138], q[136]; }
if (c[15]) { x q[175]; }
cx q[139], q[138];
ccx q[139], q[137], q[175];
cx q[175], q[136];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[139], q[137]; }
if (c[15]) { x q[175]; }
swap q[138], q[139];
ccx q[134], q[147], q[174];
cx q[174], q[146];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[134], q[147]; }
if (c[14]) { x q[174]; }
cx q[134], q[133];
ccx q[133], q[146], q[174];
cx q[174], q[147];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[133], q[146]; }
if (c[14]) { x q[174]; }
cx q[134], q[133];
ccx q[133], q[147], q[174];
cx q[174], q[146];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[133], q[147]; }
if (c[14]) { x q[174]; }
cx q[130], q[145];
cx q[132], q[131];
ccx q[131], q[146], q[175];
cx q[175], q[145];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[131], q[146]; }
if (c[15]) { x q[175]; }
cx q[132], q[131];
ccx q[132], q[147], q[173];
cx q[173], q[145];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[132], q[147]; }
if (c[13]) { x q[173]; }
cx q[131], q[146];
cx q[132], q[147];
ccx q[134], q[148], q[174];
cx q[174], q[149];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[134], q[148]; }
if (c[14]) { x q[174]; }
cx q[134], q[133];
ccx q[133], q[149], q[174];
cx q[174], q[148];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[133], q[149]; }
if (c[14]) { x q[174]; }
cx q[134], q[133];
ccx q[133], q[148], q[174];
cx q[174], q[149];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[133], q[148]; }
if (c[14]) { x q[174]; }
cx q[133], q[148];
cx q[134], q[149];
ccx q[139], q[147], q[170];
cx q[170], q[146];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[139], q[147]; }
if (c[10]) { x q[170]; }
cx q[139], q[138];
ccx q[138], q[146], q[170];
cx q[170], q[147];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[138], q[146]; }
if (c[10]) { x q[170]; }
cx q[139], q[138];
ccx q[138], q[147], q[170];
cx q[170], q[146];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[138], q[147]; }
if (c[10]) { x q[170]; }
cx q[135], q[145];
cx q[137], q[136];
ccx q[136], q[146], q[174];
cx q[174], q[145];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[136], q[146]; }
if (c[14]) { x q[174]; }
cx q[137], q[136];
ccx q[137], q[147], q[174];
cx q[174], q[145];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[137], q[147]; }
if (c[14]) { x q[174]; }
cx q[136], q[146];
cx q[137], q[147];
ccx q[139], q[148], q[171];
cx q[171], q[149];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[139], q[148]; }
if (c[11]) { x q[171]; }
cx q[139], q[138];
ccx q[138], q[149], q[170];
cx q[170], q[148];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[138], q[149]; }
if (c[10]) { x q[170]; }
cx q[139], q[138];
ccx q[138], q[148], q[170];
cx q[170], q[149];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[138], q[148]; }
if (c[10]) { x q[170]; }
cx q[138], q[148];
cx q[139], q[149];
ccx q[14], q[147], q[169];
cx q[169], q[146];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[14], q[147]; }
if (c[9]) { x q[169]; }
cx q[14], q[13];
ccx q[13], q[146], q[169];
cx q[169], q[147];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[13], q[146]; }
if (c[9]) { x q[169]; }
cx q[14], q[13];
ccx q[13], q[147], q[169];
cx q[169], q[146];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[13], q[147]; }
if (c[9]) { x q[169]; }
cx q[10], q[145];
cx q[12], q[11];
ccx q[11], q[146], q[165];
cx q[165], q[145];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[11], q[146]; }
if (c[5]) { x q[165]; }
cx q[12], q[11];
ccx q[12], q[147], q[165];
cx q[165], q[145];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[12], q[147]; }
if (c[5]) { x q[165]; }
cx q[11], q[146];
cx q[12], q[147];
ccx q[14], q[148], q[168];
cx q[168], q[149];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[14], q[148]; }
if (c[8]) { x q[168]; }
cx q[14], q[13];
ccx q[13], q[149], q[168];
cx q[168], q[148];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[13], q[149]; }
if (c[8]) { x q[168]; }
cx q[14], q[13];
ccx q[13], q[148], q[168];
cx q[168], q[149];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[13], q[148]; }
if (c[8]) { x q[168]; }
cx q[13], q[148];
cx q[14], q[149];
rz(0.11250000000000006) q[145];
cx q[148], q[145];
cx q[146], q[145];
rz(-0.11250000000000004) q[145];
cx q[146], q[145];
cx q[148], q[145];
cx q[148], q[145];
cx q[147], q[145];
rz(-0.11249999999999981) q[145];
cx q[147], q[145];
cx q[148], q[145];
cx q[148], q[145];
cx q[147], q[145];
cx q[146], q[145];
rz(-0.11249999999999993) q[145];
cx q[146], q[145];
cx q[147], q[145];
cx q[148], q[145];
cx q[149], q[145];
rz(-0.3375000000000002) q[145];
cx q[149], q[145];
cx q[149], q[145];
cx q[148], q[145];
cx q[146], q[145];
rz(-0.11250000000000002) q[145];
cx q[146], q[145];
cx q[148], q[145];
cx q[149], q[145];
cx q[149], q[145];
cx q[148], q[145];
cx q[147], q[145];
rz(-0.11249999999999999) q[145];
cx q[147], q[145];
cx q[148], q[145];
cx q[149], q[145];
cx q[149], q[145];
cx q[148], q[145];
cx q[147], q[145];
cx q[146], q[145];
rz(-0.1124999999999999) q[145];
cx q[146], q[145];
cx q[147], q[145];
cx q[148], q[145];
cx q[149], q[145];
ccx q[11], q[12], q[165];
cx q[165], q[10];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[11], q[12]; }
if (c[5]) { x q[165]; }
cx q[11], q[10];
cx q[12], q[10];
ccx q[13], q[12], q[165];
cx q[165], q[11];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[13], q[12]; }
if (c[5]) { x q[165]; }
cx q[14], q[13];
ccx q[13], q[11], q[165];
cx q[165], q[12];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[13], q[11]; }
if (c[5]) { x q[165]; }
cx q[14], q[13];
ccx q[14], q[12], q[165];
cx q[165], q[11];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[14], q[12]; }
if (c[5]) { x q[165]; }
swap q[13], q[14];
ccx q[136], q[137], q[174];
cx q[174], q[135];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[136], q[137]; }
if (c[14]) { x q[174]; }
cx q[136], q[135];
cx q[137], q[135];
ccx q[138], q[137], q[174];
cx q[174], q[136];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[138], q[137]; }
if (c[14]) { x q[174]; }
cx q[139], q[138];
ccx q[138], q[136], q[174];
cx q[174], q[137];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[138], q[136]; }
if (c[14]) { x q[174]; }
cx q[139], q[138];
ccx q[139], q[137], q[169];
cx q[169], q[136];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[139], q[137]; }
if (c[9]) { x q[169]; }
swap q[138], q[139];
ccx q[131], q[132], q[173];
cx q[173], q[130];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[131], q[132]; }
if (c[13]) { x q[173]; }
cx q[131], q[130];
cx q[132], q[130];
ccx q[133], q[132], q[173];
cx q[173], q[131];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[133], q[132]; }
if (c[13]) { x q[173]; }
cx q[134], q[133];
ccx q[133], q[131], q[173];
cx q[173], q[132];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[133], q[131]; }
if (c[13]) { x q[173]; }
cx q[134], q[133];
ccx q[134], q[132], q[173];
cx q[173], q[131];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[134], q[132]; }
if (c[13]) { x q[173]; }
swap q[133], q[134];
ccx q[14], q[147], q[172];
cx q[172], q[146];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[14], q[147]; }
if (c[12]) { x q[172]; }
cx q[14], q[13];
ccx q[13], q[146], q[172];
cx q[172], q[147];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[13], q[146]; }
if (c[12]) { x q[172]; }
cx q[14], q[13];
ccx q[13], q[147], q[172];
cx q[172], q[146];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[13], q[147]; }
if (c[12]) { x q[172]; }
cx q[10], q[145];
cx q[12], q[11];
ccx q[11], q[146], q[165];
cx q[165], q[145];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[11], q[146]; }
if (c[5]) { x q[165]; }
cx q[12], q[11];
ccx q[12], q[147], q[164];
cx q[164], q[145];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[12], q[147]; }
if (c[4]) { x q[164]; }
cx q[11], q[146];
cx q[12], q[147];
ccx q[14], q[148], q[167];
cx q[167], q[149];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[14], q[148]; }
if (c[7]) { x q[167]; }
cx q[14], q[13];
ccx q[13], q[149], q[167];
cx q[167], q[148];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[13], q[149]; }
if (c[7]) { x q[167]; }
cx q[14], q[13];
ccx q[13], q[148], q[167];
cx q[167], q[149];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[13], q[148]; }
if (c[7]) { x q[167]; }
cx q[13], q[148];
cx q[14], q[149];
ccx q[139], q[147], q[164];
cx q[164], q[146];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[139], q[147]; }
if (c[4]) { x q[164]; }
cx q[139], q[138];
ccx q[138], q[146], q[163];
cx q[163], q[147];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[138], q[146]; }
if (c[3]) { x q[163]; }
cx q[139], q[138];
ccx q[138], q[147], q[163];
cx q[163], q[146];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[138], q[147]; }
if (c[3]) { x q[163]; }
cx q[135], q[145];
cx q[137], q[136];
ccx q[136], q[146], q[164];
cx q[164], q[145];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[136], q[146]; }
if (c[4]) { x q[164]; }
cx q[137], q[136];
ccx q[137], q[147], q[164];
cx q[164], q[145];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[137], q[147]; }
if (c[4]) { x q[164]; }
cx q[136], q[146];
cx q[137], q[147];
ccx q[139], q[148], q[167];
cx q[167], q[149];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[139], q[148]; }
if (c[7]) { x q[167]; }
cx q[139], q[138];
ccx q[138], q[149], q[163];
cx q[163], q[148];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[138], q[149]; }
if (c[3]) { x q[163]; }
cx q[139], q[138];
ccx q[138], q[148], q[163];
cx q[163], q[149];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[138], q[148]; }
if (c[3]) { x q[163]; }
cx q[138], q[148];
cx q[139], q[149];
ccx q[134], q[147], q[164];
cx q[164], q[146];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[134], q[147]; }
if (c[4]) { x q[164]; }
cx q[134], q[133];
ccx q[133], q[146], q[164];
cx q[164], q[147];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[133], q[146]; }
if (c[4]) { x q[164]; }
cx q[134], q[133];
ccx q[133], q[147], q[164];
cx q[164], q[146];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[133], q[147]; }
if (c[4]) { x q[164]; }
cx q[130], q[145];
cx q[132], q[131];
ccx q[131], q[146], q[160];
cx q[160], q[145];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[131], q[146]; }
if (c[0]) { x q[160]; }
cx q[132], q[131];
ccx q[132], q[147], q[160];
cx q[160], q[145];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[132], q[147]; }
if (c[0]) { x q[160]; }
cx q[131], q[146];
cx q[132], q[147];
ccx q[134], q[148], q[162];
cx q[162], q[149];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[134], q[148]; }
if (c[2]) { x q[162]; }
cx q[134], q[133];
ccx q[133], q[149], q[162];
cx q[162], q[148];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[133], q[149]; }
if (c[2]) { x q[162]; }
cx q[134], q[133];
ccx q[133], q[148], q[162];
cx q[162], q[149];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[133], q[148]; }
if (c[2]) { x q[162]; }
cx q[133], q[148];
cx q[134], q[149];
ccx q[131], q[132], q[160];
cx q[160], q[130];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[131], q[132]; }
if (c[0]) { x q[160]; }
cx q[131], q[130];
cx q[132], q[130];
ccx q[133], q[132], q[160];
cx q[160], q[131];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[133], q[132]; }
if (c[0]) { x q[160]; }
cx q[134], q[133];
ccx q[133], q[131], q[160];
cx q[160], q[132];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[133], q[131]; }
if (c[0]) { x q[160]; }
cx q[134], q[133];
ccx q[134], q[132], q[160];
cx q[160], q[131];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[134], q[132]; }
if (c[0]) { x q[160]; }
swap q[133], q[134];
ccx q[31], q[32], q[175];
cx q[175], q[30];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[31], q[32]; }
if (c[15]) { x q[175]; }
cx q[31], q[30];
cx q[32], q[30];
ccx q[33], q[32], q[175];
cx q[175], q[31];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[33], q[32]; }
if (c[15]) { x q[175]; }
cx q[34], q[33];
ccx q[33], q[31], q[175];
cx q[175], q[32];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[33], q[31]; }
if (c[15]) { x q[175]; }
cx q[34], q[33];
ccx q[34], q[32], q[175];
cx q[175], q[31];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[34], q[32]; }
if (c[15]) { x q[175]; }
swap q[33], q[34];
ccx q[156], q[157], q[171];
cx q[171], q[155];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[156], q[157]; }
if (c[11]) { x q[171]; }
cx q[156], q[155];
cx q[157], q[155];
ccx q[158], q[157], q[171];
cx q[171], q[156];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[158], q[157]; }
if (c[11]) { x q[171]; }
cx q[159], q[158];
ccx q[158], q[156], q[170];
cx q[170], q[157];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[158], q[156]; }
if (c[10]) { x q[170]; }
cx q[159], q[158];
ccx q[159], q[157], q[170];
cx q[170], q[156];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[159], q[157]; }
if (c[10]) { x q[170]; }
swap q[158], q[159];
ccx q[154], q[127], q[175];
cx q[175], q[126];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[154], q[127]; }
if (c[15]) { x q[175]; }
cx q[154], q[153];
ccx q[153], q[126], q[175];
cx q[175], q[127];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[153], q[126]; }
if (c[15]) { x q[175]; }
cx q[154], q[153];
ccx q[153], q[127], q[171];
cx q[171], q[126];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[153], q[127]; }
if (c[11]) { x q[171]; }
cx q[150], q[125];
cx q[152], q[151];
ccx q[151], q[126], q[175];
cx q[175], q[125];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[151], q[126]; }
if (c[15]) { x q[175]; }
cx q[152], q[151];
ccx q[152], q[127], q[175];
cx q[175], q[125];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[152], q[127]; }
if (c[15]) { x q[175]; }
cx q[151], q[126];
cx q[152], q[127];
ccx q[154], q[128], q[173];
cx q[173], q[129];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[154], q[128]; }
if (c[13]) { x q[173]; }
cx q[154], q[153];
ccx q[153], q[129], q[171];
cx q[171], q[128];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[153], q[129]; }
if (c[11]) { x q[171]; }
cx q[154], q[153];
ccx q[153], q[128], q[170];
cx q[170], q[129];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[153], q[128]; }
if (c[10]) { x q[170]; }
cx q[153], q[128];
cx q[154], q[129];
ccx q[159], q[127], q[174];
cx q[174], q[126];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[159], q[127]; }
if (c[14]) { x q[174]; }
cx q[159], q[158];
ccx q[158], q[126], q[169];
cx q[169], q[127];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[158], q[126]; }
if (c[9]) { x q[169]; }
cx q[159], q[158];
ccx q[158], q[127], q[168];
cx q[168], q[126];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[158], q[127]; }
if (c[8]) { x q[168]; }
cx q[155], q[125];
cx q[157], q[156];
ccx q[156], q[126], q[169];
cx q[169], q[125];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[156], q[126]; }
if (c[9]) { x q[169]; }
cx q[157], q[156];
ccx q[157], q[127], q[169];
cx q[169], q[125];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[157], q[127]; }
if (c[9]) { x q[169]; }
cx q[156], q[126];
cx q[157], q[127];
ccx q[159], q[128], q[174];
cx q[174], q[129];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[159], q[128]; }
if (c[14]) { x q[174]; }
cx q[159], q[158];
ccx q[158], q[129], q[168];
cx q[168], q[128];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[158], q[129]; }
if (c[8]) { x q[168]; }
cx q[159], q[158];
ccx q[158], q[128], q[168];
cx q[168], q[129];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[158], q[128]; }
if (c[8]) { x q[168]; }
cx q[158], q[128];
cx q[159], q[129];
ccx q[34], q[127], q[169];
cx q[169], q[126];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[34], q[127]; }
if (c[9]) { x q[169]; }
cx q[34], q[33];
ccx q[33], q[126], q[169];
cx q[169], q[127];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[33], q[126]; }
if (c[9]) { x q[169]; }
cx q[34], q[33];
ccx q[33], q[127], q[169];
cx q[169], q[126];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[33], q[127]; }
if (c[9]) { x q[169]; }
cx q[30], q[125];
cx q[32], q[31];
ccx q[31], q[126], q[168];
cx q[168], q[125];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[31], q[126]; }
if (c[8]) { x q[168]; }
cx q[32], q[31];
ccx q[32], q[127], q[168];
cx q[168], q[125];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[32], q[127]; }
if (c[8]) { x q[168]; }
cx q[31], q[126];
cx q[32], q[127];
ccx q[34], q[128], q[174];
cx q[174], q[129];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[34], q[128]; }
if (c[14]) { x q[174]; }
cx q[34], q[33];
ccx q[33], q[129], q[169];
cx q[169], q[128];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[33], q[129]; }
if (c[9]) { x q[169]; }
cx q[34], q[33];
ccx q[33], q[128], q[169];
cx q[169], q[129];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[33], q[128]; }
if (c[9]) { x q[169]; }
cx q[33], q[128];
cx q[34], q[129];
rz(0.11250000000000006) q[125];
cx q[128], q[125];
cx q[126], q[125];
rz(-0.11250000000000004) q[125];
cx q[126], q[125];
cx q[128], q[125];
cx q[128], q[125];
cx q[127], q[125];
rz(-0.11249999999999981) q[125];
cx q[127], q[125];
cx q[128], q[125];
cx q[128], q[125];
cx q[127], q[125];
cx q[126], q[125];
rz(-0.11249999999999993) q[125];
cx q[126], q[125];
cx q[127], q[125];
cx q[128], q[125];
cx q[129], q[125];
rz(-0.3375000000000002) q[125];
cx q[129], q[125];
cx q[129], q[125];
cx q[128], q[125];
cx q[126], q[125];
rz(-0.11250000000000002) q[125];
cx q[126], q[125];
cx q[128], q[125];
cx q[129], q[125];
cx q[129], q[125];
cx q[128], q[125];
cx q[127], q[125];
rz(-0.11249999999999999) q[125];
cx q[127], q[125];
cx q[128], q[125];
cx q[129], q[125];
cx q[129], q[125];
cx q[128], q[125];
cx q[127], q[125];
cx q[126], q[125];
rz(-0.1124999999999999) q[125];
cx q[126], q[125];
cx q[127], q[125];
cx q[128], q[125];
cx q[129], q[125];
ccx q[31], q[32], q[168];
cx q[168], q[30];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[31], q[32]; }
if (c[8]) { x q[168]; }
cx q[31], q[30];
cx q[32], q[30];
ccx q[33], q[32], q[168];
cx q[168], q[31];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[33], q[32]; }
if (c[8]) { x q[168]; }
cx q[34], q[33];
ccx q[33], q[31], q[168];
cx q[168], q[32];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[33], q[31]; }
if (c[8]) { x q[168]; }
cx q[34], q[33];
ccx q[34], q[32], q[168];
cx q[168], q[31];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[34], q[32]; }
if (c[8]) { x q[168]; }
swap q[33], q[34];
ccx q[156], q[157], q[170];
cx q[170], q[155];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[156], q[157]; }
if (c[10]) { x q[170]; }
cx q[156], q[155];
cx q[157], q[155];
ccx q[158], q[157], q[170];
cx q[170], q[156];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[158], q[157]; }
if (c[10]) { x q[170]; }
cx q[159], q[158];
ccx q[158], q[156], q[170];
cx q[170], q[157];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[158], q[156]; }
if (c[10]) { x q[170]; }
cx q[159], q[158];
ccx q[159], q[157], q[170];
cx q[170], q[156];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[159], q[157]; }
if (c[10]) { x q[170]; }
swap q[158], q[159];
ccx q[151], q[152], q[175];
cx q[175], q[150];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[151], q[152]; }
if (c[15]) { x q[175]; }
cx q[151], q[150];
cx q[152], q[150];
ccx q[153], q[152], q[175];
cx q[175], q[151];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[153], q[152]; }
if (c[15]) { x q[175]; }
cx q[154], q[153];
ccx q[153], q[151], q[175];
cx q[175], q[152];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[153], q[151]; }
if (c[15]) { x q[175]; }
cx q[154], q[153];
ccx q[154], q[152], q[175];
cx q[175], q[151];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[154], q[152]; }
if (c[15]) { x q[175]; }
swap q[153], q[154];
ccx q[34], q[127], q[167];
cx q[167], q[126];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[34], q[127]; }
if (c[7]) { x q[167]; }
cx q[34], q[33];
ccx q[33], q[126], q[167];
cx q[167], q[127];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[33], q[126]; }
if (c[7]) { x q[167]; }
cx q[34], q[33];
ccx q[33], q[127], q[163];
cx q[163], q[126];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[33], q[127]; }
if (c[3]) { x q[163]; }
cx q[30], q[125];
cx q[32], q[31];
ccx q[31], q[126], q[167];
cx q[167], q[125];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[31], q[126]; }
if (c[7]) { x q[167]; }
cx q[32], q[31];
ccx q[32], q[127], q[167];
cx q[167], q[125];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[32], q[127]; }
if (c[7]) { x q[167]; }
cx q[31], q[126];
cx q[32], q[127];
ccx q[34], q[128], q[166];
cx q[166], q[129];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[34], q[128]; }
if (c[6]) { x q[166]; }
cx q[34], q[33];
ccx q[33], q[129], q[163];
cx q[163], q[128];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[33], q[129]; }
if (c[3]) { x q[163]; }
cx q[34], q[33];
ccx q[33], q[128], q[163];
cx q[163], q[129];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[33], q[128]; }
if (c[3]) { x q[163]; }
cx q[33], q[128];
cx q[34], q[129];
ccx q[159], q[127], q[164];
cx q[164], q[126];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[159], q[127]; }
if (c[4]) { x q[164]; }
cx q[159], q[158];
ccx q[158], q[126], q[164];
cx q[164], q[127];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[158], q[126]; }
if (c[4]) { x q[164]; }
cx q[159], q[158];
ccx q[158], q[127], q[162];
cx q[162], q[126];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[158], q[127]; }
if (c[2]) { x q[162]; }
cx q[155], q[125];
cx q[157], q[156];
ccx q[156], q[126], q[164];
cx q[164], q[125];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[156], q[126]; }
if (c[4]) { x q[164]; }
cx q[157], q[156];
ccx q[157], q[127], q[164];
cx q[164], q[125];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[157], q[127]; }
if (c[4]) { x q[164]; }
cx q[156], q[126];
cx q[157], q[127];
ccx q[159], q[128], q[163];
cx q[163], q[129];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[159], q[128]; }
if (c[3]) { x q[163]; }
cx q[159], q[158];
ccx q[158], q[129], q[161];
cx q[161], q[128];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[158], q[129]; }
if (c[1]) { x q[161]; }
cx q[159], q[158];
ccx q[158], q[128], q[161];
cx q[161], q[129];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[158], q[128]; }
if (c[1]) { x q[161]; }
cx q[158], q[128];
cx q[159], q[129];
ccx q[154], q[127], q[164];
cx q[164], q[126];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[154], q[127]; }
if (c[4]) { x q[164]; }
cx q[154], q[153];
ccx q[153], q[126], q[160];
cx q[160], q[127];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[153], q[126]; }
if (c[0]) { x q[160]; }
cx q[154], q[153];
ccx q[153], q[127], q[160];
cx q[160], q[126];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[153], q[127]; }
if (c[0]) { x q[160]; }
cx q[150], q[125];
cx q[152], q[151];
ccx q[151], q[126], q[164];
cx q[164], q[125];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[151], q[126]; }
if (c[4]) { x q[164]; }
cx q[152], q[151];
ccx q[152], q[127], q[164];
cx q[164], q[125];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[152], q[127]; }
if (c[4]) { x q[164]; }
cx q[151], q[126];
cx q[152], q[127];
ccx q[154], q[128], q[161];
cx q[161], q[129];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[154], q[128]; }
if (c[1]) { x q[161]; }
cx q[154], q[153];
ccx q[153], q[129], q[160];
cx q[160], q[128];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[153], q[129]; }
if (c[0]) { x q[160]; }
cx q[154], q[153];
ccx q[153], q[128], q[160];
cx q[160], q[129];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[153], q[128]; }
if (c[0]) { x q[160]; }
cx q[153], q[128];
cx q[154], q[129];
ccx q[151], q[152], q[164];
cx q[164], q[150];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[151], q[152]; }
if (c[4]) { x q[164]; }
cx q[151], q[150];
cx q[152], q[150];
ccx q[153], q[152], q[164];
cx q[164], q[151];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[153], q[152]; }
if (c[4]) { x q[164]; }
cx q[154], q[153];
ccx q[153], q[151], q[164];
cx q[164], q[152];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[153], q[151]; }
if (c[4]) { x q[164]; }
cx q[154], q[153];
ccx q[154], q[152], q[164];
cx q[164], q[151];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[154], q[152]; }
if (c[4]) { x q[164]; }
swap q[153], q[154];
ccx q[51], q[52], q[168];
cx q[168], q[50];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[51], q[52]; }
if (c[8]) { x q[168]; }
cx q[51], q[50];
cx q[52], q[50];
ccx q[53], q[52], q[168];
cx q[168], q[51];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[53], q[52]; }
if (c[8]) { x q[168]; }
cx q[54], q[53];
ccx q[53], q[51], q[168];
cx q[168], q[52];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[53], q[51]; }
if (c[8]) { x q[168]; }
cx q[54], q[53];
ccx q[54], q[52], q[168];
cx q[168], q[51];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[54], q[52]; }
if (c[8]) { x q[168]; }
swap q[53], q[54];
ccx q[16], q[17], q[169];
cx q[169], q[15];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[16], q[17]; }
if (c[9]) { x q[169]; }
cx q[16], q[15];
cx q[17], q[15];
ccx q[18], q[17], q[169];
cx q[169], q[16];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[18], q[17]; }
if (c[9]) { x q[169]; }
cx q[19], q[18];
ccx q[18], q[16], q[169];
cx q[169], q[17];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[18], q[16]; }
if (c[9]) { x q[169]; }
cx q[19], q[18];
ccx q[19], q[17], q[169];
cx q[169], q[16];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[19], q[17]; }
if (c[9]) { x q[169]; }
swap q[18], q[19];
ccx q[14], q[27], q[165];
cx q[165], q[26];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[14], q[27]; }
if (c[5]) { x q[165]; }
cx q[14], q[13];
ccx q[13], q[26], q[165];
cx q[165], q[27];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[13], q[26]; }
if (c[5]) { x q[165]; }
cx q[14], q[13];
ccx q[13], q[27], q[165];
cx q[165], q[26];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[13], q[27]; }
if (c[5]) { x q[165]; }
cx q[10], q[25];
cx q[12], q[11];
ccx q[11], q[26], q[172];
cx q[172], q[25];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[11], q[26]; }
if (c[12]) { x q[172]; }
cx q[12], q[11];
ccx q[12], q[27], q[172];
cx q[172], q[25];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[12], q[27]; }
if (c[12]) { x q[172]; }
cx q[11], q[26];
cx q[12], q[27];
ccx q[14], q[28], q[168];
cx q[168], q[29];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[14], q[28]; }
if (c[8]) { x q[168]; }
cx q[14], q[13];
ccx q[13], q[29], q[165];
cx q[165], q[28];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[13], q[29]; }
if (c[5]) { x q[165]; }
cx q[14], q[13];
ccx q[13], q[28], q[165];
cx q[165], q[29];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[13], q[28]; }
if (c[5]) { x q[165]; }
cx q[13], q[28];
cx q[14], q[29];
ccx q[19], q[27], q[172];
cx q[172], q[26];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[19], q[27]; }
if (c[12]) { x q[172]; }
cx q[19], q[18];
ccx q[18], q[26], q[172];
cx q[172], q[27];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[18], q[26]; }
if (c[12]) { x q[172]; }
cx q[19], q[18];
ccx q[18], q[27], q[172];
cx q[172], q[26];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[18], q[27]; }
if (c[12]) { x q[172]; }
cx q[15], q[25];
cx q[17], q[16];
ccx q[16], q[26], q[166];
cx q[166], q[25];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[16], q[26]; }
if (c[6]) { x q[166]; }
cx q[17], q[16];
ccx q[17], q[27], q[166];
cx q[166], q[25];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[17], q[27]; }
if (c[6]) { x q[166]; }
cx q[16], q[26];
cx q[17], q[27];
ccx q[19], q[28], q[165];
cx q[165], q[29];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[19], q[28]; }
if (c[5]) { x q[165]; }
cx q[19], q[18];
ccx q[18], q[29], q[165];
cx q[165], q[28];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[18], q[29]; }
if (c[5]) { x q[165]; }
cx q[19], q[18];
ccx q[18], q[28], q[165];
cx q[165], q[29];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[18], q[28]; }
if (c[5]) { x q[165]; }
cx q[18], q[28];
cx q[19], q[29];
ccx q[54], q[27], q[166];
cx q[166], q[26];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[54], q[27]; }
if (c[6]) { x q[166]; }
cx q[54], q[53];
ccx q[53], q[26], q[166];
cx q[166], q[27];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[53], q[26]; }
if (c[6]) { x q[166]; }
cx q[54], q[53];
ccx q[53], q[27], q[166];
cx q[166], q[26];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[53], q[27]; }
if (c[6]) { x q[166]; }
cx q[50], q[25];
cx q[52], q[51];
ccx q[51], q[26], q[162];
cx q[162], q[25];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[51], q[26]; }
if (c[2]) { x q[162]; }
cx q[52], q[51];
ccx q[52], q[27], q[162];
cx q[162], q[25];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[52], q[27]; }
if (c[2]) { x q[162]; }
cx q[51], q[26];
cx q[52], q[27];
ccx q[54], q[28], q[163];
cx q[163], q[29];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[54], q[28]; }
if (c[3]) { x q[163]; }
cx q[54], q[53];
ccx q[53], q[29], q[163];
cx q[163], q[28];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[53], q[29]; }
if (c[3]) { x q[163]; }
cx q[54], q[53];
ccx q[53], q[28], q[163];
cx q[163], q[29];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[53], q[28]; }
if (c[3]) { x q[163]; }
cx q[53], q[28];
cx q[54], q[29];
rz(0.11250000000000006) q[25];
cx q[28], q[25];
cx q[26], q[25];
rz(-0.11250000000000004) q[25];
cx q[26], q[25];
cx q[28], q[25];
cx q[28], q[25];
cx q[27], q[25];
rz(-0.11249999999999981) q[25];
cx q[27], q[25];
cx q[28], q[25];
cx q[28], q[25];
cx q[27], q[25];
cx q[26], q[25];
rz(-0.11249999999999993) q[25];
cx q[26], q[25];
cx q[27], q[25];
cx q[28], q[25];
cx q[29], q[25];
rz(-0.3375000000000002) q[25];
cx q[29], q[25];
cx q[29], q[25];
cx q[28], q[25];
cx q[26], q[25];
rz(-0.11250000000000002) q[25];
cx q[26], q[25];
cx q[28], q[25];
cx q[29], q[25];
cx q[29], q[25];
cx q[28], q[25];
cx q[27], q[25];
rz(-0.11249999999999999) q[25];
cx q[27], q[25];
cx q[28], q[25];
cx q[29], q[25];
cx q[29], q[25];
cx q[28], q[25];
cx q[27], q[25];
cx q[26], q[25];
rz(-0.1124999999999999) q[25];
cx q[26], q[25];
cx q[27], q[25];
cx q[28], q[25];
cx q[29], q[25];
ccx q[51], q[52], q[162];
cx q[162], q[50];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[51], q[52]; }
if (c[2]) { x q[162]; }
cx q[51], q[50];
cx q[52], q[50];
ccx q[53], q[52], q[162];
cx q[162], q[51];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[53], q[52]; }
if (c[2]) { x q[162]; }
cx q[54], q[53];
ccx q[53], q[51], q[162];
cx q[162], q[52];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[53], q[51]; }
if (c[2]) { x q[162]; }
cx q[54], q[53];
ccx q[54], q[52], q[162];
cx q[162], q[51];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[54], q[52]; }
if (c[2]) { x q[162]; }
swap q[53], q[54];
ccx q[16], q[17], q[167];
cx q[167], q[15];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[16], q[17]; }
if (c[7]) { x q[167]; }
cx q[16], q[15];
cx q[17], q[15];
ccx q[18], q[17], q[167];
cx q[167], q[16];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[18], q[17]; }
if (c[7]) { x q[167]; }
cx q[19], q[18];
ccx q[18], q[16], q[167];
cx q[167], q[17];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[18], q[16]; }
if (c[7]) { x q[167]; }
cx q[19], q[18];
ccx q[19], q[17], q[166];
cx q[166], q[16];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[19], q[17]; }
if (c[6]) { x q[166]; }
swap q[18], q[19];
ccx q[11], q[12], q[168];
cx q[168], q[10];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[11], q[12]; }
if (c[8]) { x q[168]; }
cx q[11], q[10];
cx q[12], q[10];
ccx q[13], q[12], q[168];
cx q[168], q[11];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[13], q[12]; }
if (c[8]) { x q[168]; }
cx q[14], q[13];
ccx q[13], q[11], q[168];
cx q[168], q[12];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[13], q[11]; }
if (c[8]) { x q[168]; }
cx q[14], q[13];
ccx q[14], q[12], q[168];
cx q[168], q[11];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[14], q[12]; }
if (c[8]) { x q[168]; }
swap q[13], q[14];
ccx q[54], q[27], q[164];
cx q[164], q[26];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[54], q[27]; }
if (c[4]) { x q[164]; }
cx q[54], q[53];
ccx q[53], q[26], q[164];
cx q[164], q[27];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[53], q[26]; }
if (c[4]) { x q[164]; }
cx q[54], q[53];
ccx q[53], q[27], q[164];
cx q[164], q[26];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[53], q[27]; }
if (c[4]) { x q[164]; }
cx q[50], q[25];
cx q[52], q[51];
ccx q[51], q[26], q[162];
cx q[162], q[25];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[51], q[26]; }
if (c[2]) { x q[162]; }
cx q[52], q[51];
ccx q[52], q[27], q[162];
cx q[162], q[25];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[52], q[27]; }
if (c[2]) { x q[162]; }
cx q[51], q[26];
cx q[52], q[27];
ccx q[54], q[28], q[160];
cx q[160], q[29];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[54], q[28]; }
if (c[0]) { x q[160]; }
cx q[54], q[53];
ccx q[53], q[29], q[160];
cx q[160], q[28];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[53], q[29]; }
if (c[0]) { x q[160]; }
cx q[54], q[53];
ccx q[53], q[28], q[160];
cx q[160], q[29];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[53], q[28]; }
if (c[0]) { x q[160]; }
cx q[53], q[28];
cx q[54], q[29];
ccx q[19], q[27], q[162];
cx q[162], q[26];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[19], q[27]; }
if (c[2]) { x q[162]; }
cx q[19], q[18];
ccx q[18], q[26], q[162];
cx q[162], q[27];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[18], q[26]; }
if (c[2]) { x q[162]; }
cx q[19], q[18];
ccx q[18], q[27], q[162];
cx q[162], q[26];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[18], q[27]; }
if (c[2]) { x q[162]; }
cx q[15], q[25];
cx q[17], q[16];
ccx q[16], q[26], q[160];
cx q[160], q[25];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[16], q[26]; }
if (c[0]) { x q[160]; }
cx q[17], q[16];
ccx q[17], q[27], q[160];
cx q[160], q[25];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[17], q[27]; }
if (c[0]) { x q[160]; }
cx q[16], q[26];
cx q[17], q[27];
ccx q[19], q[28], q[164];
cx q[164], q[29];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[19], q[28]; }
if (c[4]) { x q[164]; }
cx q[19], q[18];
ccx q[18], q[29], q[162];
cx q[162], q[28];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[18], q[29]; }
if (c[2]) { x q[162]; }
cx q[19], q[18];
ccx q[18], q[28], q[162];
cx q[162], q[29];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[18], q[28]; }
if (c[2]) { x q[162]; }
cx q[18], q[28];
cx q[19], q[29];
ccx q[14], q[27], q[160];
cx q[160], q[26];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[14], q[27]; }
if (c[0]) { x q[160]; }
cx q[14], q[13];
ccx q[13], q[26], q[160];
cx q[160], q[27];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[13], q[26]; }
if (c[0]) { x q[160]; }
cx q[14], q[13];
ccx q[13], q[27], q[160];
cx q[160], q[26];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[13], q[27]; }
if (c[0]) { x q[160]; }
cx q[10], q[25];
cx q[12], q[11];
ccx q[11], q[26], q[162];
cx q[162], q[25];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[11], q[26]; }
if (c[2]) { x q[162]; }
cx q[12], q[11];
ccx q[12], q[27], q[162];
cx q[162], q[25];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[12], q[27]; }
if (c[2]) { x q[162]; }
cx q[11], q[26];
cx q[12], q[27];
ccx q[14], q[28], q[164];
cx q[164], q[29];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[14], q[28]; }
if (c[4]) { x q[164]; }
cx q[14], q[13];
ccx q[13], q[29], q[160];
cx q[160], q[28];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[13], q[29]; }
if (c[0]) { x q[160]; }
cx q[14], q[13];
ccx q[13], q[28], q[160];
cx q[160], q[29];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[13], q[28]; }
if (c[0]) { x q[160]; }
cx q[13], q[28];
cx q[14], q[29];
ccx q[11], q[12], q[162];
cx q[162], q[10];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[11], q[12]; }
if (c[2]) { x q[162]; }
cx q[11], q[10];
cx q[12], q[10];
ccx q[13], q[12], q[162];
cx q[162], q[11];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[13], q[12]; }
if (c[2]) { x q[162]; }
cx q[14], q[13];
ccx q[13], q[11], q[162];
cx q[162], q[12];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[13], q[11]; }
if (c[2]) { x q[162]; }
cx q[14], q[13];
ccx q[14], q[12], q[162];
cx q[162], q[11];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[14], q[12]; }
if (c[2]) { x q[162]; }
swap q[13], q[14];
ccx q[71], q[72], q[169];
cx q[169], q[70];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[71], q[72]; }
if (c[9]) { x q[169]; }
cx q[71], q[70];
cx q[72], q[70];
ccx q[73], q[72], q[169];
cx q[169], q[71];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[73], q[72]; }
if (c[9]) { x q[169]; }
cx q[74], q[73];
ccx q[73], q[71], q[169];
cx q[169], q[72];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[73], q[71]; }
if (c[9]) { x q[169]; }
cx q[74], q[73];
ccx q[74], q[72], q[169];
cx q[169], q[71];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[74], q[72]; }
if (c[9]) { x q[169]; }
swap q[73], q[74];
ccx q[36], q[37], q[170];
cx q[170], q[35];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[36], q[37]; }
if (c[10]) { x q[170]; }
cx q[36], q[35];
cx q[37], q[35];
ccx q[38], q[37], q[170];
cx q[170], q[36];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[38], q[37]; }
if (c[10]) { x q[170]; }
cx q[39], q[38];
ccx q[38], q[36], q[170];
cx q[170], q[37];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[38], q[36]; }
if (c[10]) { x q[170]; }
cx q[39], q[38];
ccx q[39], q[37], q[170];
cx q[170], q[36];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[39], q[37]; }
if (c[10]) { x q[170]; }
swap q[38], q[39];
ccx q[34], q[7], q[172];
cx q[172], q[6];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[34], q[7]; }
if (c[12]) { x q[172]; }
cx q[34], q[33];
ccx q[33], q[6], q[168];
cx q[168], q[7];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[33], q[6]; }
if (c[8]) { x q[168]; }
cx q[34], q[33];
ccx q[33], q[7], q[165];
cx q[165], q[6];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[33], q[7]; }
if (c[5]) { x q[165]; }
cx q[30], q[5];
cx q[32], q[31];
ccx q[31], q[6], q[168];
cx q[168], q[5];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[31], q[6]; }
if (c[8]) { x q[168]; }
cx q[32], q[31];
ccx q[32], q[7], q[168];
cx q[168], q[5];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[32], q[7]; }
if (c[8]) { x q[168]; }
cx q[31], q[6];
cx q[32], q[7];
ccx q[34], q[8], q[172];
cx q[172], q[9];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[34], q[8]; }
if (c[12]) { x q[172]; }
cx q[34], q[33];
ccx q[33], q[9], q[165];
cx q[165], q[8];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[33], q[9]; }
if (c[5]) { x q[165]; }
cx q[34], q[33];
ccx q[33], q[8], q[165];
cx q[165], q[9];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[33], q[8]; }
if (c[5]) { x q[165]; }
cx q[33], q[8];
cx q[34], q[9];
ccx q[39], q[7], q[167];
cx q[167], q[6];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[39], q[7]; }
if (c[7]) { x q[167]; }
cx q[39], q[38];
ccx q[38], q[6], q[166];
cx q[166], q[7];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[38], q[6]; }
if (c[6]) { x q[166]; }
cx q[39], q[38];
ccx q[38], q[7], q[163];
cx q[163], q[6];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[38], q[7]; }
if (c[3]) { x q[163]; }
cx q[35], q[5];
cx q[37], q[36];
ccx q[36], q[6], q[166];
cx q[166], q[5];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[36], q[6]; }
if (c[6]) { x q[166]; }
cx q[37], q[36];
ccx q[37], q[7], q[166];
cx q[166], q[5];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[37], q[7]; }
if (c[6]) { x q[166]; }
cx q[36], q[6];
cx q[37], q[7];
ccx q[39], q[8], q[167];
cx q[167], q[9];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[39], q[8]; }
if (c[7]) { x q[167]; }
cx q[39], q[38];
ccx q[38], q[9], q[161];
cx q[161], q[8];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[38], q[9]; }
if (c[1]) { x q[161]; }
cx q[39], q[38];
ccx q[38], q[8], q[161];
cx q[161], q[9];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[38], q[8]; }
if (c[1]) { x q[161]; }
cx q[38], q[8];
cx q[39], q[9];
ccx q[74], q[7], q[166];
cx q[166], q[6];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[74], q[7]; }
if (c[6]) { x q[166]; }
cx q[74], q[73];
ccx q[73], q[6], q[166];
cx q[166], q[7];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[73], q[6]; }
if (c[6]) { x q[166]; }
cx q[74], q[73];
ccx q[73], q[7], q[166];
cx q[166], q[6];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[73], q[7]; }
if (c[6]) { x q[166]; }
cx q[70], q[5];
cx q[72], q[71];
ccx q[71], q[6], q[161];
cx q[161], q[5];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[71], q[6]; }
if (c[1]) { x q[161]; }
cx q[72], q[71];
ccx q[72], q[7], q[161];
cx q[161], q[5];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[72], q[7]; }
if (c[1]) { x q[161]; }
cx q[71], q[6];
cx q[72], q[7];
ccx q[74], q[8], q[163];
cx q[163], q[9];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[74], q[8]; }
if (c[3]) { x q[163]; }
cx q[74], q[73];
ccx q[73], q[9], q[163];
cx q[163], q[8];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[73], q[9]; }
if (c[3]) { x q[163]; }
cx q[74], q[73];
ccx q[73], q[8], q[163];
cx q[163], q[9];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[73], q[8]; }
if (c[3]) { x q[163]; }
cx q[73], q[8];
cx q[74], q[9];
rz(0.11250000000000006) q[5];
cx q[8], q[5];
cx q[6], q[5];
rz(-0.11250000000000004) q[5];
cx q[6], q[5];
cx q[8], q[5];
cx q[8], q[5];
cx q[7], q[5];
rz(-0.11249999999999981) q[5];
cx q[7], q[5];
cx q[8], q[5];
cx q[8], q[5];
cx q[7], q[5];
cx q[6], q[5];
rz(-0.11249999999999993) q[5];
cx q[6], q[5];
cx q[7], q[5];
cx q[8], q[5];
cx q[9], q[5];
rz(-0.3375000000000002) q[5];
cx q[9], q[5];
cx q[9], q[5];
cx q[8], q[5];
cx q[6], q[5];
rz(-0.11250000000000002) q[5];
cx q[6], q[5];
cx q[8], q[5];
cx q[9], q[5];
cx q[9], q[5];
cx q[8], q[5];
cx q[7], q[5];
rz(-0.11249999999999999) q[5];
cx q[7], q[5];
cx q[8], q[5];
cx q[9], q[5];
cx q[9], q[5];
cx q[8], q[5];
cx q[7], q[5];
cx q[6], q[5];
rz(-0.1124999999999999) q[5];
cx q[6], q[5];
cx q[7], q[5];
cx q[8], q[5];
cx q[9], q[5];
ccx q[71], q[72], q[161];
cx q[161], q[70];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[71], q[72]; }
if (c[1]) { x q[161]; }
cx q[71], q[70];
cx q[72], q[70];
ccx q[73], q[72], q[161];
cx q[161], q[71];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[73], q[72]; }
if (c[1]) { x q[161]; }
cx q[74], q[73];
ccx q[73], q[71], q[161];
cx q[161], q[72];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[73], q[71]; }
if (c[1]) { x q[161]; }
cx q[74], q[73];
ccx q[74], q[72], q[161];
cx q[161], q[71];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[74], q[72]; }
if (c[1]) { x q[161]; }
swap q[73], q[74];
ccx q[36], q[37], q[167];
cx q[167], q[35];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[36], q[37]; }
if (c[7]) { x q[167]; }
cx q[36], q[35];
cx q[37], q[35];
ccx q[38], q[37], q[167];
cx q[167], q[36];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[38], q[37]; }
if (c[7]) { x q[167]; }
cx q[39], q[38];
ccx q[38], q[36], q[167];
cx q[167], q[37];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[38], q[36]; }
if (c[7]) { x q[167]; }
cx q[39], q[38];
ccx q[39], q[37], q[166];
cx q[166], q[36];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[39], q[37]; }
if (c[6]) { x q[166]; }
swap q[38], q[39];
ccx q[31], q[32], q[168];
cx q[168], q[30];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[31], q[32]; }
if (c[8]) { x q[168]; }
cx q[31], q[30];
cx q[32], q[30];
ccx q[33], q[32], q[168];
cx q[168], q[31];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[33], q[32]; }
if (c[8]) { x q[168]; }
cx q[34], q[33];
ccx q[33], q[31], q[168];
cx q[168], q[32];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[33], q[31]; }
if (c[8]) { x q[168]; }
cx q[34], q[33];
ccx q[34], q[32], q[168];
cx q[168], q[31];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[34], q[32]; }
if (c[8]) { x q[168]; }
swap q[33], q[34];
ccx q[74], q[7], q[161];
cx q[161], q[6];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[74], q[7]; }
if (c[1]) { x q[161]; }
cx q[74], q[73];
ccx q[73], q[6], q[161];
cx q[161], q[7];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[73], q[6]; }
if (c[1]) { x q[161]; }
cx q[74], q[73];
ccx q[73], q[7], q[161];
cx q[161], q[6];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[73], q[7]; }
if (c[1]) { x q[161]; }
cx q[70], q[5];
cx q[72], q[71];
ccx q[71], q[6], q[163];
cx q[163], q[5];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[71], q[6]; }
if (c[3]) { x q[163]; }
cx q[72], q[71];
ccx q[72], q[7], q[163];
cx q[163], q[5];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[72], q[7]; }
if (c[3]) { x q[163]; }
cx q[71], q[6];
cx q[72], q[7];
ccx q[74], q[8], q[166];
cx q[166], q[9];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[74], q[8]; }
if (c[6]) { x q[166]; }
cx q[74], q[73];
ccx q[73], q[9], q[161];
cx q[161], q[8];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[73], q[9]; }
if (c[1]) { x q[161]; }
cx q[74], q[73];
ccx q[73], q[8], q[161];
cx q[161], q[9];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[73], q[8]; }
if (c[1]) { x q[161]; }
cx q[73], q[8];
cx q[74], q[9];
ccx q[39], q[7], q[163];
cx q[163], q[6];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[39], q[7]; }
if (c[3]) { x q[163]; }
cx q[39], q[38];
ccx q[38], q[6], q[163];
cx q[163], q[7];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[38], q[6]; }
if (c[3]) { x q[163]; }
cx q[39], q[38];
ccx q[38], q[7], q[160];
cx q[160], q[6];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[38], q[7]; }
if (c[0]) { x q[160]; }
cx q[35], q[5];
cx q[37], q[36];
ccx q[36], q[6], q[163];
cx q[163], q[5];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[36], q[6]; }
if (c[3]) { x q[163]; }
cx q[37], q[36];
ccx q[37], q[7], q[163];
cx q[163], q[5];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[37], q[7]; }
if (c[3]) { x q[163]; }
cx q[36], q[6];
cx q[37], q[7];
ccx q[39], q[8], q[161];
cx q[161], q[9];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[39], q[8]; }
if (c[1]) { x q[161]; }
cx q[39], q[38];
ccx q[38], q[9], q[160];
cx q[160], q[8];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[38], q[9]; }
if (c[0]) { x q[160]; }
cx q[39], q[38];
ccx q[38], q[8], q[160];
cx q[160], q[9];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[38], q[8]; }
if (c[0]) { x q[160]; }
cx q[38], q[8];
cx q[39], q[9];
ccx q[34], q[7], q[163];
cx q[163], q[6];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[34], q[7]; }
if (c[3]) { x q[163]; }
cx q[34], q[33];
ccx q[33], q[6], q[162];
cx q[162], q[7];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[33], q[6]; }
if (c[2]) { x q[162]; }
cx q[34], q[33];
ccx q[33], q[7], q[162];
cx q[162], q[6];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[33], q[7]; }
if (c[2]) { x q[162]; }
cx q[30], q[5];
cx q[32], q[31];
ccx q[31], q[6], q[163];
cx q[163], q[5];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[31], q[6]; }
if (c[3]) { x q[163]; }
cx q[32], q[31];
ccx q[32], q[7], q[163];
cx q[163], q[5];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[32], q[7]; }
if (c[3]) { x q[163]; }
cx q[31], q[6];
cx q[32], q[7];
ccx q[34], q[8], q[160];
cx q[160], q[9];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[34], q[8]; }
if (c[0]) { x q[160]; }
cx q[34], q[33];
ccx q[33], q[9], q[160];
cx q[160], q[8];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[33], q[9]; }
if (c[0]) { x q[160]; }
cx q[34], q[33];
ccx q[33], q[8], q[160];
cx q[160], q[9];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[33], q[8]; }
if (c[0]) { x q[160]; }
cx q[33], q[8];
cx q[34], q[9];
ccx q[31], q[32], q[163];
cx q[163], q[30];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[31], q[32]; }
if (c[3]) { x q[163]; }
cx q[31], q[30];
cx q[32], q[30];
ccx q[33], q[32], q[163];
cx q[163], q[31];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[33], q[32]; }
if (c[3]) { x q[163]; }
cx q[34], q[33];
ccx q[33], q[31], q[163];
cx q[163], q[32];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[33], q[31]; }
if (c[3]) { x q[163]; }
cx q[34], q[33];
ccx q[34], q[32], q[163];
cx q[163], q[31];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[34], q[32]; }
if (c[3]) { x q[163]; }
swap q[33], q[34];
ccx q[81], q[82], q[172];
cx q[172], q[80];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[81], q[82]; }
if (c[12]) { x q[172]; }
cx q[81], q[80];
cx q[82], q[80];
ccx q[83], q[82], q[172];
cx q[172], q[81];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[83], q[82]; }
if (c[12]) { x q[172]; }
cx q[84], q[83];
ccx q[83], q[81], q[165];
cx q[165], q[82];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[83], q[81]; }
if (c[5]) { x q[165]; }
cx q[84], q[83];
ccx q[84], q[82], q[165];
cx q[165], q[81];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[84], q[82]; }
if (c[5]) { x q[165]; }
swap q[83], q[84];
ccx q[46], q[47], q[170];
cx q[170], q[45];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[46], q[47]; }
if (c[10]) { x q[170]; }
cx q[46], q[45];
cx q[47], q[45];
ccx q[48], q[47], q[170];
cx q[170], q[46];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[48], q[47]; }
if (c[10]) { x q[170]; }
cx q[49], q[48];
ccx q[48], q[46], q[170];
cx q[170], q[47];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[48], q[46]; }
if (c[10]) { x q[170]; }
cx q[49], q[48];
ccx q[49], q[47], q[170];
cx q[170], q[46];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[49], q[47]; }
if (c[10]) { x q[170]; }
swap q[48], q[49];
ccx q[44], q[57], q[174];
cx q[174], q[56];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[44], q[57]; }
if (c[14]) { x q[174]; }
cx q[44], q[43];
ccx q[43], q[56], q[174];
cx q[174], q[57];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[43], q[56]; }
if (c[14]) { x q[174]; }
cx q[44], q[43];
ccx q[43], q[57], q[174];
cx q[174], q[56];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[43], q[57]; }
if (c[14]) { x q[174]; }
cx q[40], q[55];
cx q[42], q[41];
ccx q[41], q[56], q[175];
cx q[175], q[55];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[41], q[56]; }
if (c[15]) { x q[175]; }
cx q[42], q[41];
ccx q[42], q[57], q[175];
cx q[175], q[55];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[42], q[57]; }
if (c[15]) { x q[175]; }
cx q[41], q[56];
cx q[42], q[57];
ccx q[44], q[58], q[171];
cx q[171], q[59];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[44], q[58]; }
if (c[11]) { x q[171]; }
cx q[44], q[43];
ccx q[43], q[59], q[171];
cx q[171], q[58];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[43], q[59]; }
if (c[11]) { x q[171]; }
cx q[44], q[43];
ccx q[43], q[58], q[171];
cx q[171], q[59];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[43], q[58]; }
if (c[11]) { x q[171]; }
cx q[43], q[58];
cx q[44], q[59];
ccx q[49], q[57], q[170];
cx q[170], q[56];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[49], q[57]; }
if (c[10]) { x q[170]; }
cx q[49], q[48];
ccx q[48], q[56], q[170];
cx q[170], q[57];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[48], q[56]; }
if (c[10]) { x q[170]; }
cx q[49], q[48];
ccx q[48], q[57], q[170];
cx q[170], q[56];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[48], q[57]; }
if (c[10]) { x q[170]; }
cx q[45], q[55];
cx q[47], q[46];
ccx q[46], q[56], q[171];
cx q[171], q[55];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[46], q[56]; }
if (c[11]) { x q[171]; }
cx q[47], q[46];
ccx q[47], q[57], q[171];
cx q[171], q[55];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[47], q[57]; }
if (c[11]) { x q[171]; }
cx q[46], q[56];
cx q[47], q[57];
ccx q[49], q[58], q[175];
cx q[175], q[59];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[49], q[58]; }
if (c[15]) { x q[175]; }
cx q[49], q[48];
ccx q[48], q[59], q[170];
cx q[170], q[58];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[48], q[59]; }
if (c[10]) { x q[170]; }
cx q[49], q[48];
ccx q[48], q[58], q[169];
cx q[169], q[59];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[48], q[58]; }
if (c[9]) { x q[169]; }
cx q[48], q[58];
cx q[49], q[59];
ccx q[84], q[57], q[165];
cx q[165], q[56];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[84], q[57]; }
if (c[5]) { x q[165]; }
cx q[84], q[83];
ccx q[83], q[56], q[165];
cx q[165], q[57];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[83], q[56]; }
if (c[5]) { x q[165]; }
cx q[84], q[83];
ccx q[83], q[57], q[165];
cx q[165], q[56];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[83], q[57]; }
if (c[5]) { x q[165]; }
cx q[80], q[55];
cx q[82], q[81];
ccx q[81], q[56], q[168];
cx q[168], q[55];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[81], q[56]; }
if (c[8]) { x q[168]; }
cx q[82], q[81];
ccx q[82], q[57], q[168];
cx q[168], q[55];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[82], q[57]; }
if (c[8]) { x q[168]; }
cx q[81], q[56];
cx q[82], q[57];
ccx q[84], q[58], q[172];
cx q[172], q[59];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[84], q[58]; }
if (c[12]) { x q[172]; }
cx q[84], q[83];
ccx q[83], q[59], q[165];
cx q[165], q[58];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[83], q[59]; }
if (c[5]) { x q[165]; }
cx q[84], q[83];
ccx q[83], q[58], q[165];
cx q[165], q[59];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[83], q[58]; }
if (c[5]) { x q[165]; }
cx q[83], q[58];
cx q[84], q[59];
rz(0.11250000000000006) q[55];
cx q[58], q[55];
cx q[56], q[55];
rz(-0.11250000000000004) q[55];
cx q[56], q[55];
cx q[58], q[55];
cx q[58], q[55];
cx q[57], q[55];
rz(-0.11249999999999981) q[55];
cx q[57], q[55];
cx q[58], q[55];
cx q[58], q[55];
cx q[57], q[55];
cx q[56], q[55];
rz(-0.11249999999999993) q[55];
cx q[56], q[55];
cx q[57], q[55];
cx q[58], q[55];
cx q[59], q[55];
rz(-0.3375000000000002) q[55];
cx q[59], q[55];
cx q[59], q[55];
cx q[58], q[55];
cx q[56], q[55];
rz(-0.11250000000000002) q[55];
cx q[56], q[55];
cx q[58], q[55];
cx q[59], q[55];
cx q[59], q[55];
cx q[58], q[55];
cx q[57], q[55];
rz(-0.11249999999999999) q[55];
cx q[57], q[55];
cx q[58], q[55];
cx q[59], q[55];
cx q[59], q[55];
cx q[58], q[55];
cx q[57], q[55];
cx q[56], q[55];
rz(-0.1124999999999999) q[55];
cx q[56], q[55];
cx q[57], q[55];
cx q[58], q[55];
cx q[59], q[55];
ccx q[81], q[82], q[168];
cx q[168], q[80];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[81], q[82]; }
if (c[8]) { x q[168]; }
cx q[81], q[80];
cx q[82], q[80];
ccx q[83], q[82], q[168];
cx q[168], q[81];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[83], q[82]; }
if (c[8]) { x q[168]; }
cx q[84], q[83];
ccx q[83], q[81], q[168];
cx q[168], q[82];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[83], q[81]; }
if (c[8]) { x q[168]; }
cx q[84], q[83];
ccx q[84], q[82], q[168];
cx q[168], q[81];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[84], q[82]; }
if (c[8]) { x q[168]; }
swap q[83], q[84];
ccx q[46], q[47], q[171];
cx q[171], q[45];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[46], q[47]; }
if (c[11]) { x q[171]; }
cx q[46], q[45];
cx q[47], q[45];
ccx q[48], q[47], q[171];
cx q[171], q[46];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[48], q[47]; }
if (c[11]) { x q[171]; }
cx q[49], q[48];
ccx q[48], q[46], q[171];
cx q[171], q[47];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[48], q[46]; }
if (c[11]) { x q[171]; }
cx q[49], q[48];
ccx q[49], q[47], q[171];
cx q[171], q[46];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[49], q[47]; }
if (c[11]) { x q[171]; }
swap q[48], q[49];
ccx q[41], q[42], q[174];
cx q[174], q[40];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[41], q[42]; }
if (c[14]) { x q[174]; }
cx q[41], q[40];
cx q[42], q[40];
ccx q[43], q[42], q[174];
cx q[174], q[41];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[43], q[42]; }
if (c[14]) { x q[174]; }
cx q[44], q[43];
ccx q[43], q[41], q[174];
cx q[174], q[42];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[43], q[41]; }
if (c[14]) { x q[174]; }
cx q[44], q[43];
ccx q[44], q[42], q[174];
cx q[174], q[41];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[44], q[42]; }
if (c[14]) { x q[174]; }
swap q[43], q[44];
ccx q[84], q[57], q[168];
cx q[168], q[56];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[84], q[57]; }
if (c[8]) { x q[168]; }
cx q[84], q[83];
ccx q[83], q[56], q[168];
cx q[168], q[57];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[83], q[56]; }
if (c[8]) { x q[168]; }
cx q[84], q[83];
ccx q[83], q[57], q[168];
cx q[168], q[56];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[83], q[57]; }
if (c[8]) { x q[168]; }
cx q[80], q[55];
cx q[82], q[81];
ccx q[81], q[56], q[165];
cx q[165], q[55];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[81], q[56]; }
if (c[5]) { x q[165]; }
cx q[82], q[81];
ccx q[82], q[57], q[165];
cx q[165], q[55];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[82], q[57]; }
if (c[5]) { x q[165]; }
cx q[81], q[56];
cx q[82], q[57];
ccx q[84], q[58], q[167];
cx q[167], q[59];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[84], q[58]; }
if (c[7]) { x q[167]; }
cx q[84], q[83];
ccx q[83], q[59], q[167];
cx q[167], q[58];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[83], q[59]; }
if (c[7]) { x q[167]; }
cx q[84], q[83];
ccx q[83], q[58], q[167];
cx q[167], q[59];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[83], q[58]; }
if (c[7]) { x q[167]; }
cx q[83], q[58];
cx q[84], q[59];
ccx q[49], q[57], q[165];
cx q[165], q[56];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[49], q[57]; }
if (c[5]) { x q[165]; }
cx q[49], q[48];
ccx q[48], q[56], q[165];
cx q[165], q[57];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[48], q[56]; }
if (c[5]) { x q[165]; }
cx q[49], q[48];
ccx q[48], q[57], q[164];
cx q[164], q[56];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[48], q[57]; }
if (c[4]) { x q[164]; }
cx q[45], q[55];
cx q[47], q[46];
ccx q[46], q[56], q[165];
cx q[165], q[55];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[46], q[56]; }
if (c[5]) { x q[165]; }
cx q[47], q[46];
ccx q[47], q[57], q[165];
cx q[165], q[55];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[47], q[57]; }
if (c[5]) { x q[165]; }
cx q[46], q[56];
cx q[47], q[57];
ccx q[49], q[58], q[166];
cx q[166], q[59];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[49], q[58]; }
if (c[6]) { x q[166]; }
cx q[49], q[48];
ccx q[48], q[59], q[164];
cx q[164], q[58];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[48], q[59]; }
if (c[4]) { x q[164]; }
cx q[49], q[48];
ccx q[48], q[58], q[164];
cx q[164], q[59];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[48], q[58]; }
if (c[4]) { x q[164]; }
cx q[48], q[58];
cx q[49], q[59];
ccx q[44], q[57], q[165];
cx q[165], q[56];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[44], q[57]; }
if (c[5]) { x q[165]; }
cx q[44], q[43];
ccx q[43], q[56], q[165];
cx q[165], q[57];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[43], q[56]; }
if (c[5]) { x q[165]; }
cx q[44], q[43];
ccx q[43], q[57], q[165];
cx q[165], q[56];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[43], q[57]; }
if (c[5]) { x q[165]; }
cx q[40], q[55];
cx q[42], q[41];
ccx q[41], q[56], q[161];
cx q[161], q[55];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[41], q[56]; }
if (c[1]) { x q[161]; }
cx q[42], q[41];
ccx q[42], q[57], q[161];
cx q[161], q[55];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[42], q[57]; }
if (c[1]) { x q[161]; }
cx q[41], q[56];
cx q[42], q[57];
ccx q[44], q[58], q[164];
cx q[164], q[59];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[44], q[58]; }
if (c[4]) { x q[164]; }
cx q[44], q[43];
ccx q[43], q[59], q[164];
cx q[164], q[58];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[43], q[59]; }
if (c[4]) { x q[164]; }
cx q[44], q[43];
ccx q[43], q[58], q[164];
cx q[164], q[59];
h q[164];
c[4] = measure q[164];
if (c[4]) { cz q[43], q[58]; }
if (c[4]) { x q[164]; }
cx q[43], q[58];
cx q[44], q[59];
ccx q[41], q[42], q[161];
cx q[161], q[40];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[41], q[42]; }
if (c[1]) { x q[161]; }
cx q[41], q[40];
cx q[42], q[40];
ccx q[43], q[42], q[161];
cx q[161], q[41];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[43], q[42]; }
if (c[1]) { x q[161]; }
cx q[44], q[43];
ccx q[43], q[41], q[161];
cx q[161], q[42];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[43], q[41]; }
if (c[1]) { x q[161]; }
cx q[44], q[43];
ccx q[44], q[42], q[161];
cx q[161], q[41];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[44], q[42]; }
if (c[1]) { x q[161]; }
swap q[43], q[44];
ccx q[101], q[102], q[171];
cx q[171], q[100];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[101], q[102]; }
if (c[11]) { x q[171]; }
cx q[101], q[100];
cx q[102], q[100];
ccx q[103], q[102], q[171];
cx q[171], q[101];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[103], q[102]; }
if (c[11]) { x q[171]; }
cx q[104], q[103];
ccx q[103], q[101], q[171];
cx q[171], q[102];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[103], q[101]; }
if (c[11]) { x q[171]; }
cx q[104], q[103];
ccx q[104], q[102], q[171];
cx q[171], q[101];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[104], q[102]; }
if (c[11]) { x q[171]; }
swap q[103], q[104];
ccx q[66], q[67], q[173];
cx q[173], q[65];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[66], q[67]; }
if (c[13]) { x q[173]; }
cx q[66], q[65];
cx q[67], q[65];
ccx q[68], q[67], q[173];
cx q[173], q[66];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[68], q[67]; }
if (c[13]) { x q[173]; }
cx q[69], q[68];
ccx q[68], q[66], q[173];
cx q[173], q[67];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[68], q[66]; }
if (c[13]) { x q[173]; }
cx q[69], q[68];
ccx q[69], q[67], q[173];
cx q[173], q[66];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[69], q[67]; }
if (c[13]) { x q[173]; }
swap q[68], q[69];
ccx q[64], q[77], q[173];
cx q[173], q[76];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[64], q[77]; }
if (c[13]) { x q[173]; }
cx q[64], q[63];
ccx q[63], q[76], q[173];
cx q[173], q[77];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[63], q[76]; }
if (c[13]) { x q[173]; }
cx q[64], q[63];
ccx q[63], q[77], q[173];
cx q[173], q[76];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[63], q[77]; }
if (c[13]) { x q[173]; }
cx q[60], q[75];
cx q[62], q[61];
ccx q[61], q[76], q[174];
cx q[174], q[75];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[61], q[76]; }
if (c[14]) { x q[174]; }
cx q[62], q[61];
ccx q[62], q[77], q[174];
cx q[174], q[75];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[62], q[77]; }
if (c[14]) { x q[174]; }
cx q[61], q[76];
cx q[62], q[77];
ccx q[64], q[78], q[173];
cx q[173], q[79];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[64], q[78]; }
if (c[13]) { x q[173]; }
cx q[64], q[63];
ccx q[63], q[79], q[173];
cx q[173], q[78];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[63], q[79]; }
if (c[13]) { x q[173]; }
cx q[64], q[63];
ccx q[63], q[78], q[173];
cx q[173], q[79];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[63], q[78]; }
if (c[13]) { x q[173]; }
cx q[63], q[78];
cx q[64], q[79];
ccx q[69], q[77], q[174];
cx q[174], q[76];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[69], q[77]; }
if (c[14]) { x q[174]; }
cx q[69], q[68];
ccx q[68], q[76], q[174];
cx q[174], q[77];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[68], q[76]; }
if (c[14]) { x q[174]; }
cx q[69], q[68];
ccx q[68], q[77], q[174];
cx q[174], q[76];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[68], q[77]; }
if (c[14]) { x q[174]; }
cx q[65], q[75];
cx q[67], q[66];
ccx q[66], q[76], q[173];
cx q[173], q[75];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[66], q[76]; }
if (c[13]) { x q[173]; }
cx q[67], q[66];
ccx q[67], q[77], q[173];
cx q[173], q[75];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[67], q[77]; }
if (c[13]) { x q[173]; }
cx q[66], q[76];
cx q[67], q[77];
ccx q[69], q[78], q[174];
cx q[174], q[79];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[69], q[78]; }
if (c[14]) { x q[174]; }
cx q[69], q[68];
ccx q[68], q[79], q[174];
cx q[174], q[78];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[68], q[79]; }
if (c[14]) { x q[174]; }
cx q[69], q[68];
ccx q[68], q[78], q[174];
cx q[174], q[79];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[68], q[78]; }
if (c[14]) { x q[174]; }
cx q[68], q[78];
cx q[69], q[79];
ccx q[104], q[77], q[171];
cx q[171], q[76];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[104], q[77]; }
if (c[11]) { x q[171]; }
cx q[104], q[103];
ccx q[103], q[76], q[171];
cx q[171], q[77];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[103], q[76]; }
if (c[11]) { x q[171]; }
cx q[104], q[103];
ccx q[103], q[77], q[171];
cx q[171], q[76];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[103], q[77]; }
if (c[11]) { x q[171]; }
cx q[100], q[75];
cx q[102], q[101];
ccx q[101], q[76], q[169];
cx q[169], q[75];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[101], q[76]; }
if (c[9]) { x q[169]; }
cx q[102], q[101];
ccx q[102], q[77], q[169];
cx q[169], q[75];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[102], q[77]; }
if (c[9]) { x q[169]; }
cx q[101], q[76];
cx q[102], q[77];
ccx q[104], q[78], q[170];
cx q[170], q[79];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[104], q[78]; }
if (c[10]) { x q[170]; }
cx q[104], q[103];
ccx q[103], q[79], q[170];
cx q[170], q[78];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[103], q[79]; }
if (c[10]) { x q[170]; }
cx q[104], q[103];
ccx q[103], q[78], q[170];
cx q[170], q[79];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[103], q[78]; }
if (c[10]) { x q[170]; }
cx q[103], q[78];
cx q[104], q[79];
rz(0.11250000000000006) q[75];
cx q[78], q[75];
cx q[76], q[75];
rz(-0.11250000000000004) q[75];
cx q[76], q[75];
cx q[78], q[75];
cx q[78], q[75];
cx q[77], q[75];
rz(-0.11249999999999981) q[75];
cx q[77], q[75];
cx q[78], q[75];
cx q[78], q[75];
cx q[77], q[75];
cx q[76], q[75];
rz(-0.11249999999999993) q[75];
cx q[76], q[75];
cx q[77], q[75];
cx q[78], q[75];
cx q[79], q[75];
rz(-0.3375000000000002) q[75];
cx q[79], q[75];
cx q[79], q[75];
cx q[78], q[75];
cx q[76], q[75];
rz(-0.11250000000000002) q[75];
cx q[76], q[75];
cx q[78], q[75];
cx q[79], q[75];
cx q[79], q[75];
cx q[78], q[75];
cx q[77], q[75];
rz(-0.11249999999999999) q[75];
cx q[77], q[75];
cx q[78], q[75];
cx q[79], q[75];
cx q[79], q[75];
cx q[78], q[75];
cx q[77], q[75];
cx q[76], q[75];
rz(-0.1124999999999999) q[75];
cx q[76], q[75];
cx q[77], q[75];
cx q[78], q[75];
cx q[79], q[75];
ccx q[101], q[102], q[169];
cx q[169], q[100];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[101], q[102]; }
if (c[9]) { x q[169]; }
cx q[101], q[100];
cx q[102], q[100];
ccx q[103], q[102], q[169];
cx q[169], q[101];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[103], q[102]; }
if (c[9]) { x q[169]; }
cx q[104], q[103];
ccx q[103], q[101], q[169];
cx q[169], q[102];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[103], q[101]; }
if (c[9]) { x q[169]; }
cx q[104], q[103];
ccx q[104], q[102], q[169];
cx q[169], q[101];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[104], q[102]; }
if (c[9]) { x q[169]; }
swap q[103], q[104];
ccx q[66], q[67], q[173];
cx q[173], q[65];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[66], q[67]; }
if (c[13]) { x q[173]; }
cx q[66], q[65];
cx q[67], q[65];
ccx q[68], q[67], q[174];
cx q[174], q[66];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[68], q[67]; }
if (c[14]) { x q[174]; }
cx q[69], q[68];
ccx q[68], q[66], q[174];
cx q[174], q[67];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[68], q[66]; }
if (c[14]) { x q[174]; }
cx q[69], q[68];
ccx q[69], q[67], q[174];
cx q[174], q[66];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[69], q[67]; }
if (c[14]) { x q[174]; }
swap q[68], q[69];
ccx q[61], q[62], q[173];
cx q[173], q[60];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[61], q[62]; }
if (c[13]) { x q[173]; }
cx q[61], q[60];
cx q[62], q[60];
ccx q[63], q[62], q[173];
cx q[173], q[61];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[63], q[62]; }
if (c[13]) { x q[173]; }
cx q[64], q[63];
ccx q[63], q[61], q[173];
cx q[173], q[62];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[63], q[61]; }
if (c[13]) { x q[173]; }
cx q[64], q[63];
ccx q[64], q[62], q[173];
cx q[173], q[61];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[64], q[62]; }
if (c[13]) { x q[173]; }
swap q[63], q[64];
ccx q[104], q[77], q[172];
cx q[172], q[76];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[104], q[77]; }
if (c[12]) { x q[172]; }
cx q[104], q[103];
ccx q[103], q[76], q[172];
cx q[172], q[77];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[103], q[76]; }
if (c[12]) { x q[172]; }
cx q[104], q[103];
ccx q[103], q[77], q[172];
cx q[172], q[76];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[103], q[77]; }
if (c[12]) { x q[172]; }
cx q[100], q[75];
cx q[102], q[101];
ccx q[101], q[76], q[169];
cx q[169], q[75];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[101], q[76]; }
if (c[9]) { x q[169]; }
cx q[102], q[101];
ccx q[102], q[77], q[169];
cx q[169], q[75];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[102], q[77]; }
if (c[9]) { x q[169]; }
cx q[101], q[76];
cx q[102], q[77];
ccx q[104], q[78], q[170];
cx q[170], q[79];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[104], q[78]; }
if (c[10]) { x q[170]; }
cx q[104], q[103];
ccx q[103], q[79], q[170];
cx q[170], q[78];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[103], q[79]; }
if (c[10]) { x q[170]; }
cx q[104], q[103];
ccx q[103], q[78], q[170];
cx q[170], q[79];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[103], q[78]; }
if (c[10]) { x q[170]; }
cx q[103], q[78];
cx q[104], q[79];
ccx q[69], q[77], q[169];
cx q[169], q[76];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[69], q[77]; }
if (c[9]) { x q[169]; }
cx q[69], q[68];
ccx q[68], q[76], q[169];
cx q[169], q[77];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[68], q[76]; }
if (c[9]) { x q[169]; }
cx q[69], q[68];
ccx q[68], q[77], q[169];
cx q[169], q[76];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[68], q[77]; }
if (c[9]) { x q[169]; }
cx q[65], q[75];
cx q[67], q[66];
ccx q[66], q[76], q[170];
cx q[170], q[75];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[66], q[76]; }
if (c[10]) { x q[170]; }
cx q[67], q[66];
ccx q[67], q[77], q[170];
cx q[170], q[75];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[67], q[77]; }
if (c[10]) { x q[170]; }
cx q[66], q[76];
cx q[67], q[77];
ccx q[69], q[78], q[172];
cx q[172], q[79];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[69], q[78]; }
if (c[12]) { x q[172]; }
cx q[69], q[68];
ccx q[68], q[79], q[169];
cx q[169], q[78];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[68], q[79]; }
if (c[9]) { x q[169]; }
cx q[69], q[68];
ccx q[68], q[78], q[169];
cx q[169], q[79];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[68], q[78]; }
if (c[9]) { x q[169]; }
cx q[68], q[78];
cx q[69], q[79];
ccx q[64], q[77], q[168];
cx q[168], q[76];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[64], q[77]; }
if (c[8]) { x q[168]; }
cx q[64], q[63];
ccx q[63], q[76], q[168];
cx q[168], q[77];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[63], q[76]; }
if (c[8]) { x q[168]; }
cx q[64], q[63];
ccx q[63], q[77], q[167];
cx q[167], q[76];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[63], q[77]; }
if (c[7]) { x q[167]; }
cx q[60], q[75];
cx q[62], q[61];
ccx q[61], q[76], q[168];
cx q[168], q[75];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[61], q[76]; }
if (c[8]) { x q[168]; }
cx q[62], q[61];
ccx q[62], q[77], q[168];
cx q[168], q[75];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[62], q[77]; }
if (c[8]) { x q[168]; }
cx q[61], q[76];
cx q[62], q[77];
ccx q[64], q[78], q[169];
cx q[169], q[79];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[64], q[78]; }
if (c[9]) { x q[169]; }
cx q[64], q[63];
ccx q[63], q[79], q[167];
cx q[167], q[78];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[63], q[79]; }
if (c[7]) { x q[167]; }
cx q[64], q[63];
ccx q[63], q[78], q[167];
cx q[167], q[79];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[63], q[78]; }
if (c[7]) { x q[167]; }
cx q[63], q[78];
cx q[64], q[79];
ccx q[61], q[62], q[166];
cx q[166], q[60];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[61], q[62]; }
if (c[6]) { x q[166]; }
cx q[61], q[60];
cx q[62], q[60];
ccx q[63], q[62], q[166];
cx q[166], q[61];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[63], q[62]; }
if (c[6]) { x q[166]; }
cx q[64], q[63];
ccx q[63], q[61], q[166];
cx q[166], q[62];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[63], q[61]; }
if (c[6]) { x q[166]; }
cx q[64], q[63];
ccx q[64], q[62], q[166];
cx q[166], q[61];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[64], q[62]; }
if (c[6]) { x q[166]; }
swap q[63], q[64];
ccx q[131], q[132], q[171];
cx q[171], q[130];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[131], q[132]; }
if (c[11]) { x q[171]; }
cx q[131], q[130];
cx q[132], q[130];
ccx q[133], q[132], q[171];
cx q[171], q[131];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[133], q[132]; }
if (c[11]) { x q[171]; }
cx q[134], q[133];
ccx q[133], q[131], q[171];
cx q[171], q[132];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[133], q[131]; }
if (c[11]) { x q[171]; }
cx q[134], q[133];
ccx q[134], q[132], q[171];
cx q[171], q[131];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[134], q[132]; }
if (c[11]) { x q[171]; }
swap q[133], q[134];
ccx q[96], q[97], q[173];
cx q[173], q[95];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[96], q[97]; }
if (c[13]) { x q[173]; }
cx q[96], q[95];
cx q[97], q[95];
ccx q[98], q[97], q[173];
cx q[173], q[96];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[98], q[97]; }
if (c[13]) { x q[173]; }
cx q[99], q[98];
ccx q[98], q[96], q[173];
cx q[173], q[97];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[98], q[96]; }
if (c[13]) { x q[173]; }
cx q[99], q[98];
ccx q[99], q[97], q[173];
cx q[173], q[96];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[99], q[97]; }
if (c[13]) { x q[173]; }
swap q[98], q[99];
ccx q[94], q[107], q[175];
cx q[175], q[106];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[94], q[107]; }
if (c[15]) { x q[175]; }
cx q[94], q[93];
ccx q[93], q[106], q[175];
cx q[175], q[107];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[93], q[106]; }
if (c[15]) { x q[175]; }
cx q[94], q[93];
ccx q[93], q[107], q[175];
cx q[175], q[106];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[93], q[107]; }
if (c[15]) { x q[175]; }
cx q[90], q[105];
cx q[92], q[91];
ccx q[91], q[106], q[174];
cx q[174], q[105];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[91], q[106]; }
if (c[14]) { x q[174]; }
cx q[92], q[91];
ccx q[92], q[107], q[174];
cx q[174], q[105];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[92], q[107]; }
if (c[14]) { x q[174]; }
cx q[91], q[106];
cx q[92], q[107];
ccx q[94], q[108], q[175];
cx q[175], q[109];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[94], q[108]; }
if (c[15]) { x q[175]; }
cx q[94], q[93];
ccx q[93], q[109], q[175];
cx q[175], q[108];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[93], q[109]; }
if (c[15]) { x q[175]; }
cx q[94], q[93];
ccx q[93], q[108], q[174];
cx q[174], q[109];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[93], q[108]; }
if (c[14]) { x q[174]; }
cx q[93], q[108];
cx q[94], q[109];
ccx q[99], q[107], q[173];
cx q[173], q[106];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[99], q[107]; }
if (c[13]) { x q[173]; }
cx q[99], q[98];
ccx q[98], q[106], q[173];
cx q[173], q[107];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[98], q[106]; }
if (c[13]) { x q[173]; }
cx q[99], q[98];
ccx q[98], q[107], q[173];
cx q[173], q[106];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[98], q[107]; }
if (c[13]) { x q[173]; }
cx q[95], q[105];
cx q[97], q[96];
ccx q[96], q[106], q[174];
cx q[174], q[105];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[96], q[106]; }
if (c[14]) { x q[174]; }
cx q[97], q[96];
ccx q[97], q[107], q[174];
cx q[174], q[105];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[97], q[107]; }
if (c[14]) { x q[174]; }
cx q[96], q[106];
cx q[97], q[107];
ccx q[99], q[108], q[175];
cx q[175], q[109];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[99], q[108]; }
if (c[15]) { x q[175]; }
cx q[99], q[98];
ccx q[98], q[109], q[173];
cx q[173], q[108];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[98], q[109]; }
if (c[13]) { x q[173]; }
cx q[99], q[98];
ccx q[98], q[108], q[173];
cx q[173], q[109];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[98], q[108]; }
if (c[13]) { x q[173]; }
cx q[98], q[108];
cx q[99], q[109];
ccx q[134], q[107], q[171];
cx q[171], q[106];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[134], q[107]; }
if (c[11]) { x q[171]; }
cx q[134], q[133];
ccx q[133], q[106], q[171];
cx q[171], q[107];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[133], q[106]; }
if (c[11]) { x q[171]; }
cx q[134], q[133];
ccx q[133], q[107], q[171];
cx q[171], q[106];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[133], q[107]; }
if (c[11]) { x q[171]; }
cx q[130], q[105];
cx q[132], q[131];
ccx q[131], q[106], q[173];
cx q[173], q[105];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[131], q[106]; }
if (c[13]) { x q[173]; }
cx q[132], q[131];
ccx q[132], q[107], q[173];
cx q[173], q[105];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[132], q[107]; }
if (c[13]) { x q[173]; }
cx q[131], q[106];
cx q[132], q[107];
ccx q[134], q[108], q[174];
cx q[174], q[109];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[134], q[108]; }
if (c[14]) { x q[174]; }
cx q[134], q[133];
ccx q[133], q[109], q[171];
cx q[171], q[108];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[133], q[109]; }
if (c[11]) { x q[171]; }
cx q[134], q[133];
ccx q[133], q[108], q[171];
cx q[171], q[109];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[133], q[108]; }
if (c[11]) { x q[171]; }
cx q[133], q[108];
cx q[134], q[109];
rz(0.11250000000000006) q[105];
cx q[108], q[105];
cx q[106], q[105];
rz(-0.11250000000000004) q[105];
cx q[106], q[105];
cx q[108], q[105];
cx q[108], q[105];
cx q[107], q[105];
rz(-0.11249999999999981) q[105];
cx q[107], q[105];
cx q[108], q[105];
cx q[108], q[105];
cx q[107], q[105];
cx q[106], q[105];
rz(-0.11249999999999993) q[105];
cx q[106], q[105];
cx q[107], q[105];
cx q[108], q[105];
cx q[109], q[105];
rz(-0.3375000000000002) q[105];
cx q[109], q[105];
cx q[109], q[105];
cx q[108], q[105];
cx q[106], q[105];
rz(-0.11250000000000002) q[105];
cx q[106], q[105];
cx q[108], q[105];
cx q[109], q[105];
cx q[109], q[105];
cx q[108], q[105];
cx q[107], q[105];
rz(-0.11249999999999999) q[105];
cx q[107], q[105];
cx q[108], q[105];
cx q[109], q[105];
cx q[109], q[105];
cx q[108], q[105];
cx q[107], q[105];
cx q[106], q[105];
rz(-0.1124999999999999) q[105];
cx q[106], q[105];
cx q[107], q[105];
cx q[108], q[105];
cx q[109], q[105];
ccx q[131], q[132], q[173];
cx q[173], q[130];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[131], q[132]; }
if (c[13]) { x q[173]; }
cx q[131], q[130];
cx q[132], q[130];
ccx q[133], q[132], q[173];
cx q[173], q[131];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[133], q[132]; }
if (c[13]) { x q[173]; }
cx q[134], q[133];
ccx q[133], q[131], q[173];
cx q[173], q[132];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[133], q[131]; }
if (c[13]) { x q[173]; }
cx q[134], q[133];
ccx q[134], q[132], q[173];
cx q[173], q[131];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[134], q[132]; }
if (c[13]) { x q[173]; }
swap q[133], q[134];
ccx q[96], q[97], q[175];
cx q[175], q[95];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[96], q[97]; }
if (c[15]) { x q[175]; }
cx q[96], q[95];
cx q[97], q[95];
ccx q[98], q[97], q[175];
cx q[175], q[96];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[98], q[97]; }
if (c[15]) { x q[175]; }
cx q[99], q[98];
ccx q[98], q[96], q[175];
cx q[175], q[97];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[98], q[96]; }
if (c[15]) { x q[175]; }
cx q[99], q[98];
ccx q[99], q[97], q[175];
cx q[175], q[96];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[99], q[97]; }
if (c[15]) { x q[175]; }
swap q[98], q[99];
ccx q[91], q[92], q[175];
cx q[175], q[90];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[91], q[92]; }
if (c[15]) { x q[175]; }
cx q[91], q[90];
cx q[92], q[90];
ccx q[93], q[92], q[174];
cx q[174], q[91];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[93], q[92]; }
if (c[14]) { x q[174]; }
cx q[94], q[93];
ccx q[93], q[91], q[174];
cx q[174], q[92];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[93], q[91]; }
if (c[14]) { x q[174]; }
cx q[94], q[93];
ccx q[94], q[92], q[171];
cx q[171], q[91];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[94], q[92]; }
if (c[11]) { x q[171]; }
swap q[93], q[94];
ccx q[134], q[107], q[172];
cx q[172], q[106];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[134], q[107]; }
if (c[12]) { x q[172]; }
cx q[134], q[133];
ccx q[133], q[106], q[172];
cx q[172], q[107];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[133], q[106]; }
if (c[12]) { x q[172]; }
cx q[134], q[133];
ccx q[133], q[107], q[172];
cx q[172], q[106];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[133], q[107]; }
if (c[12]) { x q[172]; }
cx q[130], q[105];
cx q[132], q[131];
ccx q[131], q[106], q[170];
cx q[170], q[105];
h q[170];
c[10] = measure q[170];
if (c[10]) { cz q[131], q[106]; }
if (c[10]) { x q[170]; }
cx q[132], q[131];
ccx q[132], q[107], q[169];
cx q[169], q[105];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[132], q[107]; }
if (c[9]) { x q[169]; }
cx q[131], q[106];
cx q[132], q[107];
ccx q[134], q[108], q[173];
cx q[173], q[109];
h q[173];
c[13] = measure q[173];
if (c[13]) { cz q[134], q[108]; }
if (c[13]) { x q[173]; }
cx q[134], q[133];
ccx q[133], q[109], q[172];
cx q[172], q[108];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[133], q[109]; }
if (c[12]) { x q[172]; }
cx q[134], q[133];
ccx q[133], q[108], q[172];
cx q[172], q[109];
h q[172];
c[12] = measure q[172];
if (c[12]) { cz q[133], q[108]; }
if (c[12]) { x q[172]; }
cx q[133], q[108];
cx q[134], q[109];
ccx q[99], q[107], q[169];
cx q[169], q[106];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[99], q[107]; }
if (c[9]) { x q[169]; }
cx q[99], q[98];
ccx q[98], q[106], q[167];
cx q[167], q[107];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[98], q[106]; }
if (c[7]) { x q[167]; }
cx q[99], q[98];
ccx q[98], q[107], q[167];
cx q[167], q[106];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[98], q[107]; }
if (c[7]) { x q[167]; }
cx q[95], q[105];
cx q[97], q[96];
ccx q[96], q[106], q[169];
cx q[169], q[105];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[96], q[106]; }
if (c[9]) { x q[169]; }
cx q[97], q[96];
ccx q[97], q[107], q[169];
cx q[169], q[105];
h q[169];
c[9] = measure q[169];
if (c[9]) { cz q[97], q[107]; }
if (c[9]) { x q[169]; }
cx q[96], q[106];
cx q[97], q[107];
ccx q[99], q[108], q[168];
cx q[168], q[109];
h q[168];
c[8] = measure q[168];
if (c[8]) { cz q[99], q[108]; }
if (c[8]) { x q[168]; }
cx q[99], q[98];
ccx q[98], q[109], q[167];
cx q[167], q[108];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[98], q[109]; }
if (c[7]) { x q[167]; }
cx q[99], q[98];
ccx q[98], q[108], q[167];
cx q[167], q[109];
h q[167];
c[7] = measure q[167];
if (c[7]) { cz q[98], q[108]; }
if (c[7]) { x q[167]; }
cx q[98], q[108];
cx q[99], q[109];
ccx q[94], q[107], q[166];
cx q[166], q[106];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[94], q[107]; }
if (c[6]) { x q[166]; }
cx q[94], q[93];
ccx q[93], q[106], q[166];
cx q[166], q[107];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[93], q[106]; }
if (c[6]) { x q[166]; }
cx q[94], q[93];
ccx q[93], q[107], q[166];
cx q[166], q[106];
h q[166];
c[6] = measure q[166];
if (c[6]) { cz q[93], q[107]; }
if (c[6]) { x q[166]; }
cx q[90], q[105];
cx q[92], q[91];
ccx q[91], q[106], q[162];
cx q[162], q[105];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[91], q[106]; }
if (c[2]) { x q[162]; }
cx q[92], q[91];
ccx q[92], q[107], q[162];
cx q[162], q[105];
h q[162];
c[2] = measure q[162];
if (c[2]) { cz q[92], q[107]; }
if (c[2]) { x q[162]; }
cx q[91], q[106];
cx q[92], q[107];
ccx q[94], q[108], q[165];
cx q[165], q[109];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[94], q[108]; }
if (c[5]) { x q[165]; }
cx q[94], q[93];
ccx q[93], q[109], q[165];
cx q[165], q[108];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[93], q[109]; }
if (c[5]) { x q[165]; }
cx q[94], q[93];
ccx q[93], q[108], q[165];
cx q[165], q[109];
h q[165];
c[5] = measure q[165];
if (c[5]) { cz q[93], q[108]; }
if (c[5]) { x q[165]; }
cx q[93], q[108];
cx q[94], q[109];
ccx q[91], q[92], q[160];
cx q[160], q[90];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[91], q[92]; }
if (c[0]) { x q[160]; }
cx q[91], q[90];
cx q[92], q[90];
ccx q[93], q[92], q[160];
cx q[160], q[91];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[93], q[92]; }
if (c[0]) { x q[160]; }
cx q[94], q[93];
ccx q[93], q[91], q[160];
cx q[160], q[92];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[93], q[91]; }
if (c[0]) { x q[160]; }
cx q[94], q[93];
ccx q[94], q[92], q[160];
cx q[160], q[91];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[94], q[92]; }
if (c[0]) { x q[160]; }
swap q[93], q[94];
ccx q[151], q[152], q[175];
cx q[175], q[150];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[151], q[152]; }
if (c[15]) { x q[175]; }
cx q[151], q[150];
cx q[152], q[150];
ccx q[153], q[152], q[175];
cx q[175], q[151];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[153], q[152]; }
if (c[15]) { x q[175]; }
cx q[154], q[153];
ccx q[153], q[151], q[175];
cx q[175], q[152];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[153], q[151]; }
if (c[15]) { x q[175]; }
cx q[154], q[153];
ccx q[154], q[152], q[175];
cx q[175], q[151];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[154], q[152]; }
if (c[15]) { x q[175]; }
swap q[153], q[154];
ccx q[116], q[117], q[174];
cx q[174], q[115];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[116], q[117]; }
if (c[14]) { x q[174]; }
cx q[116], q[115];
cx q[117], q[115];
ccx q[118], q[117], q[171];
cx q[171], q[116];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[118], q[117]; }
if (c[11]) { x q[171]; }
cx q[119], q[118];
ccx q[118], q[116], q[171];
cx q[171], q[117];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[118], q[116]; }
if (c[11]) { x q[171]; }
cx q[119], q[118];
ccx q[119], q[117], q[171];
cx q[171], q[116];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[119], q[117]; }
if (c[11]) { x q[171]; }
swap q[118], q[119];
ccx q[114], q[87], q[174];
cx q[174], q[86];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[114], q[87]; }
if (c[14]) { x q[174]; }
cx q[114], q[113];
ccx q[113], q[86], q[174];
cx q[174], q[87];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[113], q[86]; }
if (c[14]) { x q[174]; }
cx q[114], q[113];
ccx q[113], q[87], q[174];
cx q[174], q[86];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[113], q[87]; }
if (c[14]) { x q[174]; }
cx q[110], q[85];
cx q[112], q[111];
ccx q[111], q[86], q[175];
cx q[175], q[85];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[111], q[86]; }
if (c[15]) { x q[175]; }
cx q[112], q[111];
ccx q[112], q[87], q[175];
cx q[175], q[85];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[112], q[87]; }
if (c[15]) { x q[175]; }
cx q[111], q[86];
cx q[112], q[87];
ccx q[114], q[88], q[171];
cx q[171], q[89];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[114], q[88]; }
if (c[11]) { x q[171]; }
cx q[114], q[113];
ccx q[113], q[89], q[171];
cx q[171], q[88];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[113], q[89]; }
if (c[11]) { x q[171]; }
cx q[114], q[113];
ccx q[113], q[88], q[171];
cx q[171], q[89];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[113], q[88]; }
if (c[11]) { x q[171]; }
cx q[113], q[88];
cx q[114], q[89];
ccx q[119], q[87], q[175];
cx q[175], q[86];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[119], q[87]; }
if (c[15]) { x q[175]; }
cx q[119], q[118];
ccx q[118], q[86], q[175];
cx q[175], q[87];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[118], q[86]; }
if (c[15]) { x q[175]; }
cx q[119], q[118];
ccx q[118], q[87], q[175];
cx q[175], q[86];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[118], q[87]; }
if (c[15]) { x q[175]; }
cx q[115], q[85];
cx q[117], q[116];
ccx q[116], q[86], q[171];
cx q[171], q[85];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[116], q[86]; }
if (c[11]) { x q[171]; }
cx q[117], q[116];
ccx q[117], q[87], q[171];
cx q[171], q[85];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[117], q[87]; }
if (c[11]) { x q[171]; }
cx q[116], q[86];
cx q[117], q[87];
ccx q[119], q[88], q[174];
cx q[174], q[89];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[119], q[88]; }
if (c[14]) { x q[174]; }
cx q[119], q[118];
ccx q[118], q[89], q[174];
cx q[174], q[88];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[118], q[89]; }
if (c[14]) { x q[174]; }
cx q[119], q[118];
ccx q[118], q[88], q[174];
cx q[174], q[89];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[118], q[88]; }
if (c[14]) { x q[174]; }
cx q[118], q[88];
cx q[119], q[89];
ccx q[154], q[87], q[171];
cx q[171], q[86];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[154], q[87]; }
if (c[11]) { x q[171]; }
cx q[154], q[153];
ccx q[153], q[86], q[171];
cx q[171], q[87];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[153], q[86]; }
if (c[11]) { x q[171]; }
cx q[154], q[153];
ccx q[153], q[87], q[171];
cx q[171], q[86];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[153], q[87]; }
if (c[11]) { x q[171]; }
cx q[150], q[85];
cx q[152], q[151];
ccx q[151], q[86], q[174];
cx q[174], q[85];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[151], q[86]; }
if (c[14]) { x q[174]; }
cx q[152], q[151];
ccx q[152], q[87], q[174];
cx q[174], q[85];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[152], q[87]; }
if (c[14]) { x q[174]; }
cx q[151], q[86];
cx q[152], q[87];
ccx q[154], q[88], q[175];
cx q[175], q[89];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[154], q[88]; }
if (c[15]) { x q[175]; }
cx q[154], q[153];
ccx q[153], q[89], q[171];
cx q[171], q[88];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[153], q[89]; }
if (c[11]) { x q[171]; }
cx q[154], q[153];
ccx q[153], q[88], q[171];
cx q[171], q[89];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[153], q[88]; }
if (c[11]) { x q[171]; }
cx q[153], q[88];
cx q[154], q[89];
rz(0.11250000000000006) q[85];
cx q[88], q[85];
cx q[86], q[85];
rz(-0.11250000000000004) q[85];
cx q[86], q[85];
cx q[88], q[85];
cx q[88], q[85];
cx q[87], q[85];
rz(-0.11249999999999981) q[85];
cx q[87], q[85];
cx q[88], q[85];
cx q[88], q[85];
cx q[87], q[85];
cx q[86], q[85];
rz(-0.11249999999999993) q[85];
cx q[86], q[85];
cx q[87], q[85];
cx q[88], q[85];
cx q[89], q[85];
rz(-0.3375000000000002) q[85];
cx q[89], q[85];
cx q[89], q[85];
cx q[88], q[85];
cx q[86], q[85];
rz(-0.11250000000000002) q[85];
cx q[86], q[85];
cx q[88], q[85];
cx q[89], q[85];
cx q[89], q[85];
cx q[88], q[85];
cx q[87], q[85];
rz(-0.11249999999999999) q[85];
cx q[87], q[85];
cx q[88], q[85];
cx q[89], q[85];
cx q[89], q[85];
cx q[88], q[85];
cx q[87], q[85];
cx q[86], q[85];
rz(-0.1124999999999999) q[85];
cx q[86], q[85];
cx q[87], q[85];
cx q[88], q[85];
cx q[89], q[85];
ccx q[151], q[152], q[174];
cx q[174], q[150];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[151], q[152]; }
if (c[14]) { x q[174]; }
cx q[151], q[150];
cx q[152], q[150];
ccx q[153], q[152], q[174];
cx q[174], q[151];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[153], q[152]; }
if (c[14]) { x q[174]; }
cx q[154], q[153];
ccx q[153], q[151], q[174];
cx q[174], q[152];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[153], q[151]; }
if (c[14]) { x q[174]; }
cx q[154], q[153];
ccx q[154], q[152], q[174];
cx q[174], q[151];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[154], q[152]; }
if (c[14]) { x q[174]; }
swap q[153], q[154];
ccx q[116], q[117], q[175];
cx q[175], q[115];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[116], q[117]; }
if (c[15]) { x q[175]; }
cx q[116], q[115];
cx q[117], q[115];
ccx q[118], q[117], q[175];
cx q[175], q[116];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[118], q[117]; }
if (c[15]) { x q[175]; }
cx q[119], q[118];
ccx q[118], q[116], q[171];
cx q[171], q[117];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[118], q[116]; }
if (c[11]) { x q[171]; }
cx q[119], q[118];
ccx q[119], q[117], q[171];
cx q[171], q[116];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[119], q[117]; }
if (c[11]) { x q[171]; }
swap q[118], q[119];
ccx q[111], q[112], q[175];
cx q[175], q[110];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[111], q[112]; }
if (c[15]) { x q[175]; }
cx q[111], q[110];
cx q[112], q[110];
ccx q[113], q[112], q[175];
cx q[175], q[111];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[113], q[112]; }
if (c[15]) { x q[175]; }
cx q[114], q[113];
ccx q[113], q[111], q[171];
cx q[171], q[112];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[113], q[111]; }
if (c[11]) { x q[171]; }
cx q[114], q[113];
ccx q[114], q[112], q[171];
cx q[171], q[111];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[114], q[112]; }
if (c[11]) { x q[171]; }
swap q[113], q[114];
ccx q[154], q[87], q[161];
cx q[161], q[86];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[154], q[87]; }
if (c[1]) { x q[161]; }
cx q[154], q[153];
ccx q[153], q[86], q[161];
cx q[161], q[87];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[153], q[86]; }
if (c[1]) { x q[161]; }
cx q[154], q[153];
ccx q[153], q[87], q[161];
cx q[161], q[86];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[153], q[87]; }
if (c[1]) { x q[161]; }
cx q[150], q[85];
cx q[152], q[151];
ccx q[151], q[86], q[160];
cx q[160], q[85];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[151], q[86]; }
if (c[0]) { x q[160]; }
cx q[152], q[151];
ccx q[152], q[87], q[160];
cx q[160], q[85];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[152], q[87]; }
if (c[0]) { x q[160]; }
cx q[151], q[86];
cx q[152], q[87];
ccx q[154], q[88], q[163];
cx q[163], q[89];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[154], q[88]; }
if (c[3]) { x q[163]; }
cx q[154], q[153];
ccx q[153], q[89], q[161];
cx q[161], q[88];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[153], q[89]; }
if (c[1]) { x q[161]; }
cx q[154], q[153];
ccx q[153], q[88], q[161];
cx q[161], q[89];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[153], q[88]; }
if (c[1]) { x q[161]; }
cx q[153], q[88];
cx q[154], q[89];
ccx q[119], q[87], q[160];
cx q[160], q[86];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[119], q[87]; }
if (c[0]) { x q[160]; }
cx q[119], q[118];
ccx q[118], q[86], q[160];
cx q[160], q[87];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[118], q[86]; }
if (c[0]) { x q[160]; }
cx q[119], q[118];
ccx q[118], q[87], q[160];
cx q[160], q[86];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[118], q[87]; }
if (c[0]) { x q[160]; }
cx q[115], q[85];
cx q[117], q[116];
ccx q[116], q[86], q[161];
cx q[161], q[85];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[116], q[86]; }
if (c[1]) { x q[161]; }
cx q[117], q[116];
ccx q[117], q[87], q[161];
cx q[161], q[85];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[117], q[87]; }
if (c[1]) { x q[161]; }
cx q[116], q[86];
cx q[117], q[87];
ccx q[119], q[88], q[163];
cx q[163], q[89];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[119], q[88]; }
if (c[3]) { x q[163]; }
cx q[119], q[118];
ccx q[118], q[89], q[160];
cx q[160], q[88];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[118], q[89]; }
if (c[0]) { x q[160]; }
cx q[119], q[118];
ccx q[118], q[88], q[160];
cx q[160], q[89];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[118], q[88]; }
if (c[0]) { x q[160]; }
cx q[118], q[88];
cx q[119], q[89];
ccx q[114], q[87], q[161];
cx q[161], q[86];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[114], q[87]; }
if (c[1]) { x q[161]; }
cx q[114], q[113];
ccx q[113], q[86], q[161];
cx q[161], q[87];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[113], q[86]; }
if (c[1]) { x q[161]; }
cx q[114], q[113];
ccx q[113], q[87], q[161];
cx q[161], q[86];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[113], q[87]; }
if (c[1]) { x q[161]; }
cx q[110], q[85];
cx q[112], q[111];
ccx q[111], q[86], q[160];
cx q[160], q[85];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[111], q[86]; }
if (c[0]) { x q[160]; }
cx q[112], q[111];
ccx q[112], q[87], q[160];
cx q[160], q[85];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[112], q[87]; }
if (c[0]) { x q[160]; }
cx q[111], q[86];
cx q[112], q[87];
ccx q[114], q[88], q[163];
cx q[163], q[89];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[114], q[88]; }
if (c[3]) { x q[163]; }
cx q[114], q[113];
ccx q[113], q[89], q[161];
cx q[161], q[88];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[113], q[89]; }
if (c[1]) { x q[161]; }
cx q[114], q[113];
ccx q[113], q[88], q[161];
cx q[161], q[89];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[113], q[88]; }
if (c[1]) { x q[161]; }
cx q[113], q[88];
cx q[114], q[89];
ccx q[111], q[112], q[160];
cx q[160], q[110];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[111], q[112]; }
if (c[0]) { x q[160]; }
cx q[111], q[110];
cx q[112], q[110];
ccx q[113], q[112], q[160];
cx q[160], q[111];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[113], q[112]; }
if (c[0]) { x q[160]; }
cx q[114], q[113];
ccx q[113], q[111], q[160];
cx q[160], q[112];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[113], q[111]; }
if (c[0]) { x q[160]; }
cx q[114], q[113];
ccx q[114], q[112], q[160];
cx q[160], q[111];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[114], q[112]; }
if (c[0]) { x q[160]; }
swap q[113], q[114];
ccx q[1], q[2], q[175];
cx q[175], q[0];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[1], q[2]; }
if (c[15]) { x q[175]; }
cx q[1], q[0];
cx q[2], q[0];
ccx q[3], q[2], q[175];
cx q[175], q[1];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[3], q[2]; }
if (c[15]) { x q[175]; }
cx q[4], q[3];
ccx q[3], q[1], q[171];
cx q[171], q[2];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[3], q[1]; }
if (c[11]) { x q[171]; }
cx q[4], q[3];
ccx q[4], q[2], q[171];
cx q[171], q[1];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[4], q[2]; }
if (c[11]) { x q[171]; }
swap q[3], q[4];
ccx q[126], q[127], q[174];
cx q[174], q[125];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[126], q[127]; }
if (c[14]) { x q[174]; }
cx q[126], q[125];
cx q[127], q[125];
ccx q[128], q[127], q[174];
cx q[174], q[126];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[128], q[127]; }
if (c[14]) { x q[174]; }
cx q[129], q[128];
ccx q[128], q[126], q[174];
cx q[174], q[127];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[128], q[126]; }
if (c[14]) { x q[174]; }
cx q[129], q[128];
ccx q[129], q[127], q[174];
cx q[174], q[126];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[129], q[127]; }
if (c[14]) { x q[174]; }
swap q[128], q[129];
ccx q[124], q[137], q[175];
cx q[175], q[136];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[124], q[137]; }
if (c[15]) { x q[175]; }
cx q[124], q[123];
ccx q[123], q[136], q[175];
cx q[175], q[137];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[123], q[136]; }
if (c[15]) { x q[175]; }
cx q[124], q[123];
ccx q[123], q[137], q[171];
cx q[171], q[136];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[123], q[137]; }
if (c[11]) { x q[171]; }
cx q[120], q[135];
cx q[122], q[121];
ccx q[121], q[136], q[175];
cx q[175], q[135];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[121], q[136]; }
if (c[15]) { x q[175]; }
cx q[122], q[121];
ccx q[122], q[137], q[174];
cx q[174], q[135];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[122], q[137]; }
if (c[14]) { x q[174]; }
cx q[121], q[136];
cx q[122], q[137];
ccx q[124], q[138], q[171];
cx q[171], q[139];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[124], q[138]; }
if (c[11]) { x q[171]; }
cx q[124], q[123];
ccx q[123], q[139], q[171];
cx q[171], q[138];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[123], q[139]; }
if (c[11]) { x q[171]; }
cx q[124], q[123];
ccx q[123], q[138], q[171];
cx q[171], q[139];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[123], q[138]; }
if (c[11]) { x q[171]; }
cx q[123], q[138];
cx q[124], q[139];
ccx q[129], q[137], q[174];
cx q[174], q[136];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[129], q[137]; }
if (c[14]) { x q[174]; }
cx q[129], q[128];
ccx q[128], q[136], q[174];
cx q[174], q[137];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[128], q[136]; }
if (c[14]) { x q[174]; }
cx q[129], q[128];
ccx q[128], q[137], q[174];
cx q[174], q[136];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[128], q[137]; }
if (c[14]) { x q[174]; }
cx q[125], q[135];
cx q[127], q[126];
ccx q[126], q[136], q[171];
cx q[171], q[135];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[126], q[136]; }
if (c[11]) { x q[171]; }
cx q[127], q[126];
ccx q[127], q[137], q[171];
cx q[171], q[135];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[127], q[137]; }
if (c[11]) { x q[171]; }
cx q[126], q[136];
cx q[127], q[137];
ccx q[129], q[138], q[175];
cx q[175], q[139];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[129], q[138]; }
if (c[15]) { x q[175]; }
cx q[129], q[128];
ccx q[128], q[139], q[174];
cx q[174], q[138];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[128], q[139]; }
if (c[14]) { x q[174]; }
cx q[129], q[128];
ccx q[128], q[138], q[174];
cx q[174], q[139];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[128], q[138]; }
if (c[14]) { x q[174]; }
cx q[128], q[138];
cx q[129], q[139];
ccx q[4], q[137], q[171];
cx q[171], q[136];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[4], q[137]; }
if (c[11]) { x q[171]; }
cx q[4], q[3];
ccx q[3], q[136], q[171];
cx q[171], q[137];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[3], q[136]; }
if (c[11]) { x q[171]; }
cx q[4], q[3];
ccx q[3], q[137], q[171];
cx q[171], q[136];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[3], q[137]; }
if (c[11]) { x q[171]; }
cx q[0], q[135];
cx q[2], q[1];
ccx q[1], q[136], q[174];
cx q[174], q[135];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[1], q[136]; }
if (c[14]) { x q[174]; }
cx q[2], q[1];
ccx q[2], q[137], q[174];
cx q[174], q[135];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[2], q[137]; }
if (c[14]) { x q[174]; }
cx q[1], q[136];
cx q[2], q[137];
ccx q[4], q[138], q[175];
cx q[175], q[139];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[4], q[138]; }
if (c[15]) { x q[175]; }
cx q[4], q[3];
ccx q[3], q[139], q[171];
cx q[171], q[138];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[3], q[139]; }
if (c[11]) { x q[171]; }
cx q[4], q[3];
ccx q[3], q[138], q[171];
cx q[171], q[139];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[3], q[138]; }
if (c[11]) { x q[171]; }
cx q[3], q[138];
cx q[4], q[139];
rz(0.11250000000000006) q[135];
cx q[138], q[135];
cx q[136], q[135];
rz(-0.11250000000000004) q[135];
cx q[136], q[135];
cx q[138], q[135];
cx q[138], q[135];
cx q[137], q[135];
rz(-0.11249999999999981) q[135];
cx q[137], q[135];
cx q[138], q[135];
cx q[138], q[135];
cx q[137], q[135];
cx q[136], q[135];
rz(-0.11249999999999993) q[135];
cx q[136], q[135];
cx q[137], q[135];
cx q[138], q[135];
cx q[139], q[135];
rz(-0.3375000000000002) q[135];
cx q[139], q[135];
cx q[139], q[135];
cx q[138], q[135];
cx q[136], q[135];
rz(-0.11250000000000002) q[135];
cx q[136], q[135];
cx q[138], q[135];
cx q[139], q[135];
cx q[139], q[135];
cx q[138], q[135];
cx q[137], q[135];
rz(-0.11249999999999999) q[135];
cx q[137], q[135];
cx q[138], q[135];
cx q[139], q[135];
cx q[139], q[135];
cx q[138], q[135];
cx q[137], q[135];
cx q[136], q[135];
rz(-0.1124999999999999) q[135];
cx q[136], q[135];
cx q[137], q[135];
cx q[138], q[135];
cx q[139], q[135];
ccx q[1], q[2], q[174];
cx q[174], q[0];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[1], q[2]; }
if (c[14]) { x q[174]; }
cx q[1], q[0];
cx q[2], q[0];
ccx q[3], q[2], q[174];
cx q[174], q[1];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[3], q[2]; }
if (c[14]) { x q[174]; }
cx q[4], q[3];
ccx q[3], q[1], q[174];
cx q[174], q[2];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[3], q[1]; }
if (c[14]) { x q[174]; }
cx q[4], q[3];
ccx q[4], q[2], q[174];
cx q[174], q[1];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[4], q[2]; }
if (c[14]) { x q[174]; }
swap q[3], q[4];
ccx q[126], q[127], q[175];
cx q[175], q[125];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[126], q[127]; }
if (c[15]) { x q[175]; }
cx q[126], q[125];
cx q[127], q[125];
ccx q[128], q[127], q[175];
cx q[175], q[126];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[128], q[127]; }
if (c[15]) { x q[175]; }
cx q[129], q[128];
ccx q[128], q[126], q[171];
cx q[171], q[127];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[128], q[126]; }
if (c[11]) { x q[171]; }
cx q[129], q[128];
ccx q[129], q[127], q[171];
cx q[171], q[126];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[129], q[127]; }
if (c[11]) { x q[171]; }
swap q[128], q[129];
ccx q[121], q[122], q[175];
cx q[175], q[120];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[121], q[122]; }
if (c[15]) { x q[175]; }
cx q[121], q[120];
cx q[122], q[120];
ccx q[123], q[122], q[175];
cx q[175], q[121];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[123], q[122]; }
if (c[15]) { x q[175]; }
cx q[124], q[123];
ccx q[123], q[121], q[171];
cx q[171], q[122];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[123], q[121]; }
if (c[11]) { x q[171]; }
cx q[124], q[123];
ccx q[124], q[122], q[171];
cx q[171], q[121];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[124], q[122]; }
if (c[11]) { x q[171]; }
swap q[123], q[124];
ccx q[4], q[137], q[160];
cx q[160], q[136];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[4], q[137]; }
if (c[0]) { x q[160]; }
cx q[4], q[3];
ccx q[3], q[136], q[160];
cx q[160], q[137];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[3], q[136]; }
if (c[0]) { x q[160]; }
cx q[4], q[3];
ccx q[3], q[137], q[160];
cx q[160], q[136];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[3], q[137]; }
if (c[0]) { x q[160]; }
cx q[0], q[135];
cx q[2], q[1];
ccx q[1], q[136], q[161];
cx q[161], q[135];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[1], q[136]; }
if (c[1]) { x q[161]; }
cx q[2], q[1];
ccx q[2], q[137], q[161];
cx q[161], q[135];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[2], q[137]; }
if (c[1]) { x q[161]; }
cx q[1], q[136];
cx q[2], q[137];
ccx q[4], q[138], q[163];
cx q[163], q[139];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[4], q[138]; }
if (c[3]) { x q[163]; }
cx q[4], q[3];
ccx q[3], q[139], q[160];
cx q[160], q[138];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[3], q[139]; }
if (c[0]) { x q[160]; }
cx q[4], q[3];
ccx q[3], q[138], q[160];
cx q[160], q[139];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[3], q[138]; }
if (c[0]) { x q[160]; }
cx q[3], q[138];
cx q[4], q[139];
ccx q[129], q[137], q[161];
cx q[161], q[136];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[129], q[137]; }
if (c[1]) { x q[161]; }
cx q[129], q[128];
ccx q[128], q[136], q[161];
cx q[161], q[137];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[128], q[136]; }
if (c[1]) { x q[161]; }
cx q[129], q[128];
ccx q[128], q[137], q[161];
cx q[161], q[136];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[128], q[137]; }
if (c[1]) { x q[161]; }
cx q[125], q[135];
cx q[127], q[126];
ccx q[126], q[136], q[160];
cx q[160], q[135];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[126], q[136]; }
if (c[0]) { x q[160]; }
cx q[127], q[126];
ccx q[127], q[137], q[160];
cx q[160], q[135];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[127], q[137]; }
if (c[0]) { x q[160]; }
cx q[126], q[136];
cx q[127], q[137];
ccx q[129], q[138], q[163];
cx q[163], q[139];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[129], q[138]; }
if (c[3]) { x q[163]; }
cx q[129], q[128];
ccx q[128], q[139], q[161];
cx q[161], q[138];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[128], q[139]; }
if (c[1]) { x q[161]; }
cx q[129], q[128];
ccx q[128], q[138], q[161];
cx q[161], q[139];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[128], q[138]; }
if (c[1]) { x q[161]; }
cx q[128], q[138];
cx q[129], q[139];
ccx q[124], q[137], q[160];
cx q[160], q[136];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[124], q[137]; }
if (c[0]) { x q[160]; }
cx q[124], q[123];
ccx q[123], q[136], q[160];
cx q[160], q[137];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[123], q[136]; }
if (c[0]) { x q[160]; }
cx q[124], q[123];
ccx q[123], q[137], q[160];
cx q[160], q[136];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[123], q[137]; }
if (c[0]) { x q[160]; }
cx q[120], q[135];
cx q[122], q[121];
ccx q[121], q[136], q[161];
cx q[161], q[135];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[121], q[136]; }
if (c[1]) { x q[161]; }
cx q[122], q[121];
ccx q[122], q[137], q[161];
cx q[161], q[135];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[122], q[137]; }
if (c[1]) { x q[161]; }
cx q[121], q[136];
cx q[122], q[137];
ccx q[124], q[138], q[163];
cx q[163], q[139];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[124], q[138]; }
if (c[3]) { x q[163]; }
cx q[124], q[123];
ccx q[123], q[139], q[160];
cx q[160], q[138];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[123], q[139]; }
if (c[0]) { x q[160]; }
cx q[124], q[123];
ccx q[123], q[138], q[160];
cx q[160], q[139];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[123], q[138]; }
if (c[0]) { x q[160]; }
cx q[123], q[138];
cx q[124], q[139];
ccx q[121], q[122], q[161];
cx q[161], q[120];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[121], q[122]; }
if (c[1]) { x q[161]; }
cx q[121], q[120];
cx q[122], q[120];
ccx q[123], q[122], q[161];
cx q[161], q[121];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[123], q[122]; }
if (c[1]) { x q[161]; }
cx q[124], q[123];
ccx q[123], q[121], q[161];
cx q[161], q[122];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[123], q[121]; }
if (c[1]) { x q[161]; }
cx q[124], q[123];
ccx q[124], q[122], q[161];
cx q[161], q[121];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[124], q[122]; }
if (c[1]) { x q[161]; }
swap q[123], q[124];
ccx q[21], q[22], q[175];
cx q[175], q[20];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[21], q[22]; }
if (c[15]) { x q[175]; }
cx q[21], q[20];
cx q[22], q[20];
ccx q[23], q[22], q[175];
cx q[175], q[21];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[23], q[22]; }
if (c[15]) { x q[175]; }
cx q[24], q[23];
ccx q[23], q[21], q[171];
cx q[171], q[22];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[23], q[21]; }
if (c[11]) { x q[171]; }
cx q[24], q[23];
ccx q[24], q[22], q[171];
cx q[171], q[21];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[24], q[22]; }
if (c[11]) { x q[171]; }
swap q[23], q[24];
ccx q[146], q[147], q[174];
cx q[174], q[145];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[146], q[147]; }
if (c[14]) { x q[174]; }
cx q[146], q[145];
cx q[147], q[145];
ccx q[148], q[147], q[174];
cx q[174], q[146];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[148], q[147]; }
if (c[14]) { x q[174]; }
cx q[149], q[148];
ccx q[148], q[146], q[174];
cx q[174], q[147];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[148], q[146]; }
if (c[14]) { x q[174]; }
cx q[149], q[148];
ccx q[149], q[147], q[174];
cx q[174], q[146];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[149], q[147]; }
if (c[14]) { x q[174]; }
swap q[148], q[149];
ccx q[144], q[157], q[175];
cx q[175], q[156];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[144], q[157]; }
if (c[15]) { x q[175]; }
cx q[144], q[143];
ccx q[143], q[156], q[175];
cx q[175], q[157];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[143], q[156]; }
if (c[15]) { x q[175]; }
cx q[144], q[143];
ccx q[143], q[157], q[171];
cx q[171], q[156];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[143], q[157]; }
if (c[11]) { x q[171]; }
cx q[140], q[155];
cx q[142], q[141];
ccx q[141], q[156], q[175];
cx q[175], q[155];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[141], q[156]; }
if (c[15]) { x q[175]; }
cx q[142], q[141];
ccx q[142], q[157], q[174];
cx q[174], q[155];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[142], q[157]; }
if (c[14]) { x q[174]; }
cx q[141], q[156];
cx q[142], q[157];
ccx q[144], q[158], q[171];
cx q[171], q[159];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[144], q[158]; }
if (c[11]) { x q[171]; }
cx q[144], q[143];
ccx q[143], q[159], q[171];
cx q[171], q[158];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[143], q[159]; }
if (c[11]) { x q[171]; }
cx q[144], q[143];
ccx q[143], q[158], q[171];
cx q[171], q[159];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[143], q[158]; }
if (c[11]) { x q[171]; }
cx q[143], q[158];
cx q[144], q[159];
ccx q[149], q[157], q[174];
cx q[174], q[156];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[149], q[157]; }
if (c[14]) { x q[174]; }
cx q[149], q[148];
ccx q[148], q[156], q[174];
cx q[174], q[157];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[148], q[156]; }
if (c[14]) { x q[174]; }
cx q[149], q[148];
ccx q[148], q[157], q[174];
cx q[174], q[156];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[148], q[157]; }
if (c[14]) { x q[174]; }
cx q[145], q[155];
cx q[147], q[146];
ccx q[146], q[156], q[171];
cx q[171], q[155];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[146], q[156]; }
if (c[11]) { x q[171]; }
cx q[147], q[146];
ccx q[147], q[157], q[171];
cx q[171], q[155];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[147], q[157]; }
if (c[11]) { x q[171]; }
cx q[146], q[156];
cx q[147], q[157];
ccx q[149], q[158], q[175];
cx q[175], q[159];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[149], q[158]; }
if (c[15]) { x q[175]; }
cx q[149], q[148];
ccx q[148], q[159], q[174];
cx q[174], q[158];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[148], q[159]; }
if (c[14]) { x q[174]; }
cx q[149], q[148];
ccx q[148], q[158], q[174];
cx q[174], q[159];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[148], q[158]; }
if (c[14]) { x q[174]; }
cx q[148], q[158];
cx q[149], q[159];
ccx q[24], q[157], q[171];
cx q[171], q[156];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[24], q[157]; }
if (c[11]) { x q[171]; }
cx q[24], q[23];
ccx q[23], q[156], q[171];
cx q[171], q[157];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[23], q[156]; }
if (c[11]) { x q[171]; }
cx q[24], q[23];
ccx q[23], q[157], q[171];
cx q[171], q[156];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[23], q[157]; }
if (c[11]) { x q[171]; }
cx q[20], q[155];
cx q[22], q[21];
ccx q[21], q[156], q[174];
cx q[174], q[155];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[21], q[156]; }
if (c[14]) { x q[174]; }
cx q[22], q[21];
ccx q[22], q[157], q[174];
cx q[174], q[155];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[22], q[157]; }
if (c[14]) { x q[174]; }
cx q[21], q[156];
cx q[22], q[157];
ccx q[24], q[158], q[175];
cx q[175], q[159];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[24], q[158]; }
if (c[15]) { x q[175]; }
cx q[24], q[23];
ccx q[23], q[159], q[171];
cx q[171], q[158];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[23], q[159]; }
if (c[11]) { x q[171]; }
cx q[24], q[23];
ccx q[23], q[158], q[171];
cx q[171], q[159];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[23], q[158]; }
if (c[11]) { x q[171]; }
cx q[23], q[158];
cx q[24], q[159];
rz(0.11250000000000006) q[155];
cx q[158], q[155];
cx q[156], q[155];
rz(-0.11250000000000004) q[155];
cx q[156], q[155];
cx q[158], q[155];
cx q[158], q[155];
cx q[157], q[155];
rz(-0.11249999999999981) q[155];
cx q[157], q[155];
cx q[158], q[155];
cx q[158], q[155];
cx q[157], q[155];
cx q[156], q[155];
rz(-0.11249999999999993) q[155];
cx q[156], q[155];
cx q[157], q[155];
cx q[158], q[155];
cx q[159], q[155];
rz(-0.3375000000000002) q[155];
cx q[159], q[155];
cx q[159], q[155];
cx q[158], q[155];
cx q[156], q[155];
rz(-0.11250000000000002) q[155];
cx q[156], q[155];
cx q[158], q[155];
cx q[159], q[155];
cx q[159], q[155];
cx q[158], q[155];
cx q[157], q[155];
rz(-0.11249999999999999) q[155];
cx q[157], q[155];
cx q[158], q[155];
cx q[159], q[155];
cx q[159], q[155];
cx q[158], q[155];
cx q[157], q[155];
cx q[156], q[155];
rz(-0.1124999999999999) q[155];
cx q[156], q[155];
cx q[157], q[155];
cx q[158], q[155];
cx q[159], q[155];
ccx q[21], q[22], q[174];
cx q[174], q[20];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[21], q[22]; }
if (c[14]) { x q[174]; }
cx q[21], q[20];
cx q[22], q[20];
ccx q[23], q[22], q[174];
cx q[174], q[21];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[23], q[22]; }
if (c[14]) { x q[174]; }
cx q[24], q[23];
ccx q[23], q[21], q[174];
cx q[174], q[22];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[23], q[21]; }
if (c[14]) { x q[174]; }
cx q[24], q[23];
ccx q[24], q[22], q[174];
cx q[174], q[21];
h q[174];
c[14] = measure q[174];
if (c[14]) { cz q[24], q[22]; }
if (c[14]) { x q[174]; }
swap q[23], q[24];
ccx q[146], q[147], q[175];
cx q[175], q[145];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[146], q[147]; }
if (c[15]) { x q[175]; }
cx q[146], q[145];
cx q[147], q[145];
ccx q[148], q[147], q[175];
cx q[175], q[146];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[148], q[147]; }
if (c[15]) { x q[175]; }
cx q[149], q[148];
ccx q[148], q[146], q[171];
cx q[171], q[147];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[148], q[146]; }
if (c[11]) { x q[171]; }
cx q[149], q[148];
ccx q[149], q[147], q[171];
cx q[171], q[146];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[149], q[147]; }
if (c[11]) { x q[171]; }
swap q[148], q[149];
ccx q[141], q[142], q[175];
cx q[175], q[140];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[141], q[142]; }
if (c[15]) { x q[175]; }
cx q[141], q[140];
cx q[142], q[140];
ccx q[143], q[142], q[175];
cx q[175], q[141];
h q[175];
c[15] = measure q[175];
if (c[15]) { cz q[143], q[142]; }
if (c[15]) { x q[175]; }
cx q[144], q[143];
ccx q[143], q[141], q[171];
cx q[171], q[142];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[143], q[141]; }
if (c[11]) { x q[171]; }
cx q[144], q[143];
ccx q[144], q[142], q[171];
cx q[171], q[141];
h q[171];
c[11] = measure q[171];
if (c[11]) { cz q[144], q[142]; }
if (c[11]) { x q[171]; }
swap q[143], q[144];
ccx q[24], q[157], q[161];
cx q[161], q[156];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[24], q[157]; }
if (c[1]) { x q[161]; }
cx q[24], q[23];
ccx q[23], q[156], q[161];
cx q[161], q[157];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[23], q[156]; }
if (c[1]) { x q[161]; }
cx q[24], q[23];
ccx q[23], q[157], q[161];
cx q[161], q[156];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[23], q[157]; }
if (c[1]) { x q[161]; }
cx q[20], q[155];
cx q[22], q[21];
ccx q[21], q[156], q[160];
cx q[160], q[155];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[21], q[156]; }
if (c[0]) { x q[160]; }
cx q[22], q[21];
ccx q[22], q[157], q[160];
cx q[160], q[155];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[22], q[157]; }
if (c[0]) { x q[160]; }
cx q[21], q[156];
cx q[22], q[157];
ccx q[24], q[158], q[163];
cx q[163], q[159];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[24], q[158]; }
if (c[3]) { x q[163]; }
cx q[24], q[23];
ccx q[23], q[159], q[161];
cx q[161], q[158];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[23], q[159]; }
if (c[1]) { x q[161]; }
cx q[24], q[23];
ccx q[23], q[158], q[161];
cx q[161], q[159];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[23], q[158]; }
if (c[1]) { x q[161]; }
cx q[23], q[158];
cx q[24], q[159];
ccx q[149], q[157], q[160];
cx q[160], q[156];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[149], q[157]; }
if (c[0]) { x q[160]; }
cx q[149], q[148];
ccx q[148], q[156], q[160];
cx q[160], q[157];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[148], q[156]; }
if (c[0]) { x q[160]; }
cx q[149], q[148];
ccx q[148], q[157], q[160];
cx q[160], q[156];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[148], q[157]; }
if (c[0]) { x q[160]; }
cx q[145], q[155];
cx q[147], q[146];
ccx q[146], q[156], q[161];
cx q[161], q[155];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[146], q[156]; }
if (c[1]) { x q[161]; }
cx q[147], q[146];
ccx q[147], q[157], q[161];
cx q[161], q[155];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[147], q[157]; }
if (c[1]) { x q[161]; }
cx q[146], q[156];
cx q[147], q[157];
ccx q[149], q[158], q[163];
cx q[163], q[159];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[149], q[158]; }
if (c[3]) { x q[163]; }
cx q[149], q[148];
ccx q[148], q[159], q[160];
cx q[160], q[158];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[148], q[159]; }
if (c[0]) { x q[160]; }
cx q[149], q[148];
ccx q[148], q[158], q[160];
cx q[160], q[159];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[148], q[158]; }
if (c[0]) { x q[160]; }
cx q[148], q[158];
cx q[149], q[159];
ccx q[144], q[157], q[161];
cx q[161], q[156];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[144], q[157]; }
if (c[1]) { x q[161]; }
cx q[144], q[143];
ccx q[143], q[156], q[161];
cx q[161], q[157];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[143], q[156]; }
if (c[1]) { x q[161]; }
cx q[144], q[143];
ccx q[143], q[157], q[161];
cx q[161], q[156];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[143], q[157]; }
if (c[1]) { x q[161]; }
cx q[140], q[155];
cx q[142], q[141];
ccx q[141], q[156], q[160];
cx q[160], q[155];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[141], q[156]; }
if (c[0]) { x q[160]; }
cx q[142], q[141];
ccx q[142], q[157], q[160];
cx q[160], q[155];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[142], q[157]; }
if (c[0]) { x q[160]; }
cx q[141], q[156];
cx q[142], q[157];
ccx q[144], q[158], q[163];
cx q[163], q[159];
h q[163];
c[3] = measure q[163];
if (c[3]) { cz q[144], q[158]; }
if (c[3]) { x q[163]; }
cx q[144], q[143];
ccx q[143], q[159], q[161];
cx q[161], q[158];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[143], q[159]; }
if (c[1]) { x q[161]; }
cx q[144], q[143];
ccx q[143], q[158], q[161];
cx q[161], q[159];
h q[161];
c[1] = measure q[161];
if (c[1]) { cz q[143], q[158]; }
if (c[1]) { x q[161]; }
cx q[143], q[158];
cx q[144], q[159];
ccx q[141], q[142], q[160];
cx q[160], q[140];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[141], q[142]; }
if (c[0]) { x q[160]; }
cx q[141], q[140];
cx q[142], q[140];
ccx q[143], q[142], q[160];
cx q[160], q[141];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[143], q[142]; }
if (c[0]) { x q[160]; }
cx q[144], q[143];
ccx q[143], q[141], q[160];
cx q[160], q[142];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[143], q[141]; }
if (c[0]) { x q[160]; }
cx q[144], q[143];
ccx q[144], q[142], q[160];
cx q[160], q[141];
h q[160];
c[0] = measure q[160];
if (c[0]) { cz q[144], q[142]; }
if (c[0]) { x q[160]; }
swap q[143], q[144];
