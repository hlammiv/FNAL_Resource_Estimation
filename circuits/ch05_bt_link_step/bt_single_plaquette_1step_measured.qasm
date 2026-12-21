OPENQASM 3.0;
include "stdgates.inc";
bit[2] c;
qubit[22] q;
h q[0];
sdg q[1];
cz q[1], q[2];
cx q[2], q[1];
h q[1];
cx q[1], q[2];
cx q[4], q[3];
ccx q[0], q[3], q[20];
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
cx q[20], q[1];
s q[1];
t q[1];
sdg q[1];
h q[1];
t q[1];
h q[1];
s q[1];
cx q[20], q[1];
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
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[0], q[3]; }
if (c[0]) { x q[20]; }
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
ccx q[1], q[2], q[20];
ccx q[20], q[0], q[21];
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
rz(0.04218750000000009) q[21];
cx q[3], q[21];
cx q[4], q[21];
rz(0.12656250000000038) q[21];
cx q[4], q[21];
cx q[3], q[21];
x q[0];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[20], q[0]; }
if (c[1]) { x q[21]; }
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[1], q[2]; }
if (c[0]) { x q[20]; }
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
ccx q[0], q[3], q[20];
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
cx q[20], q[1];
sdg q[1];
h q[1];
tdg q[1];
h q[1];
s q[1];
tdg q[1];
sdg q[1];
cx q[20], q[1];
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
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[0], q[3]; }
if (c[0]) { x q[20]; }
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
ccx q[5], q[8], q[20];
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
cx q[20], q[6];
s q[6];
t q[6];
sdg q[6];
h q[6];
t q[6];
h q[6];
s q[6];
cx q[20], q[6];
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
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[5], q[8]; }
if (c[0]) { x q[20]; }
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
ccx q[6], q[7], q[20];
ccx q[20], q[5], q[21];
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
rz(0.04218750000000009) q[21];
cx q[8], q[21];
cx q[9], q[21];
rz(0.12656250000000038) q[21];
cx q[9], q[21];
cx q[8], q[21];
x q[5];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[20], q[5]; }
if (c[1]) { x q[21]; }
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[6], q[7]; }
if (c[0]) { x q[20]; }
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
ccx q[5], q[8], q[20];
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
cx q[20], q[6];
sdg q[6];
h q[6];
tdg q[6];
h q[6];
s q[6];
tdg q[6];
sdg q[6];
cx q[20], q[6];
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
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[5], q[8]; }
if (c[0]) { x q[20]; }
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
ccx q[10], q[13], q[20];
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
cx q[20], q[11];
s q[11];
t q[11];
sdg q[11];
h q[11];
t q[11];
h q[11];
s q[11];
cx q[20], q[11];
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
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[10], q[13]; }
if (c[0]) { x q[20]; }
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
ccx q[11], q[12], q[20];
ccx q[20], q[10], q[21];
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
rz(0.04218750000000009) q[21];
cx q[13], q[21];
cx q[14], q[21];
rz(0.12656250000000038) q[21];
cx q[14], q[21];
cx q[13], q[21];
x q[10];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[20], q[10]; }
if (c[1]) { x q[21]; }
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[11], q[12]; }
if (c[0]) { x q[20]; }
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
ccx q[10], q[13], q[20];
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
cx q[20], q[11];
sdg q[11];
h q[11];
tdg q[11];
h q[11];
s q[11];
tdg q[11];
sdg q[11];
cx q[20], q[11];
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
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[10], q[13]; }
if (c[0]) { x q[20]; }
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
ccx q[15], q[18], q[20];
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
cx q[20], q[16];
s q[16];
t q[16];
sdg q[16];
h q[16];
t q[16];
h q[16];
s q[16];
cx q[20], q[16];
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
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[15], q[18]; }
if (c[0]) { x q[20]; }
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
ccx q[16], q[17], q[20];
ccx q[20], q[15], q[21];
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
rz(0.04218750000000009) q[21];
cx q[18], q[21];
cx q[19], q[21];
rz(0.12656250000000038) q[21];
cx q[19], q[21];
cx q[18], q[21];
x q[15];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[20], q[15]; }
if (c[1]) { x q[21]; }
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[16], q[17]; }
if (c[0]) { x q[20]; }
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
ccx q[15], q[18], q[20];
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
cx q[20], q[16];
sdg q[16];
h q[16];
tdg q[16];
h q[16];
s q[16];
tdg q[16];
sdg q[16];
cx q[20], q[16];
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
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[15], q[18]; }
if (c[0]) { x q[20]; }
cx q[19], q[18];
cx q[16], q[17];
h q[16];
cx q[17], q[16];
cz q[16], q[17];
s q[16];
h q[15];
ccx q[11], q[12], q[21];
cx q[21], q[10];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[11], q[12]; }
if (c[1]) { x q[21]; }
cx q[11], q[10];
cx q[12], q[10];
ccx q[13], q[12], q[21];
cx q[21], q[11];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[13], q[12]; }
if (c[1]) { x q[21]; }
cx q[14], q[13];
ccx q[13], q[11], q[21];
cx q[21], q[12];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[13], q[11]; }
if (c[1]) { x q[21]; }
cx q[14], q[13];
ccx q[14], q[12], q[21];
cx q[21], q[11];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[14], q[12]; }
if (c[1]) { x q[21]; }
swap q[13], q[14];
ccx q[16], q[17], q[20];
cx q[20], q[15];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[16], q[17]; }
if (c[0]) { x q[20]; }
cx q[16], q[15];
cx q[17], q[15];
ccx q[18], q[17], q[20];
cx q[20], q[16];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[18], q[17]; }
if (c[0]) { x q[20]; }
cx q[19], q[18];
ccx q[18], q[16], q[20];
cx q[20], q[17];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[18], q[16]; }
if (c[0]) { x q[20]; }
cx q[19], q[18];
ccx q[19], q[17], q[20];
cx q[20], q[16];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[19], q[17]; }
if (c[0]) { x q[20]; }
swap q[18], q[19];
ccx q[4], q[7], q[21];
cx q[21], q[6];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[4], q[7]; }
if (c[1]) { x q[21]; }
cx q[4], q[3];
ccx q[3], q[6], q[21];
cx q[21], q[7];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[3], q[6]; }
if (c[1]) { x q[21]; }
cx q[4], q[3];
ccx q[3], q[7], q[21];
cx q[21], q[6];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[3], q[7]; }
if (c[1]) { x q[21]; }
cx q[0], q[5];
cx q[2], q[1];
ccx q[1], q[6], q[21];
cx q[21], q[5];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[1], q[6]; }
if (c[1]) { x q[21]; }
cx q[2], q[1];
ccx q[2], q[7], q[21];
cx q[21], q[5];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[2], q[7]; }
if (c[1]) { x q[21]; }
cx q[1], q[6];
cx q[2], q[7];
ccx q[4], q[8], q[21];
cx q[21], q[9];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[4], q[8]; }
if (c[1]) { x q[21]; }
cx q[4], q[3];
ccx q[3], q[9], q[21];
cx q[21], q[8];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[3], q[9]; }
if (c[1]) { x q[21]; }
cx q[4], q[3];
ccx q[3], q[8], q[21];
cx q[21], q[9];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[3], q[8]; }
if (c[1]) { x q[21]; }
cx q[3], q[8];
cx q[4], q[9];
ccx q[19], q[7], q[20];
cx q[20], q[6];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[19], q[7]; }
if (c[0]) { x q[20]; }
cx q[19], q[18];
ccx q[18], q[6], q[20];
cx q[20], q[7];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[18], q[6]; }
if (c[0]) { x q[20]; }
cx q[19], q[18];
ccx q[18], q[7], q[20];
cx q[20], q[6];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[18], q[7]; }
if (c[0]) { x q[20]; }
cx q[15], q[5];
cx q[17], q[16];
ccx q[16], q[6], q[21];
cx q[21], q[5];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[16], q[6]; }
if (c[1]) { x q[21]; }
cx q[17], q[16];
ccx q[17], q[7], q[21];
cx q[21], q[5];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[17], q[7]; }
if (c[1]) { x q[21]; }
cx q[16], q[6];
cx q[17], q[7];
ccx q[19], q[8], q[20];
cx q[20], q[9];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[19], q[8]; }
if (c[0]) { x q[20]; }
cx q[19], q[18];
ccx q[18], q[9], q[20];
cx q[20], q[8];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[18], q[9]; }
if (c[0]) { x q[20]; }
cx q[19], q[18];
ccx q[18], q[8], q[20];
cx q[20], q[9];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[18], q[8]; }
if (c[0]) { x q[20]; }
cx q[18], q[8];
cx q[19], q[9];
ccx q[14], q[7], q[21];
cx q[21], q[6];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[14], q[7]; }
if (c[1]) { x q[21]; }
cx q[14], q[13];
ccx q[13], q[6], q[21];
cx q[21], q[7];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[13], q[6]; }
if (c[1]) { x q[21]; }
cx q[14], q[13];
ccx q[13], q[7], q[21];
cx q[21], q[6];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[13], q[7]; }
if (c[1]) { x q[21]; }
cx q[10], q[5];
cx q[12], q[11];
ccx q[11], q[6], q[20];
cx q[20], q[5];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[11], q[6]; }
if (c[0]) { x q[20]; }
cx q[12], q[11];
ccx q[12], q[7], q[20];
cx q[20], q[5];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[12], q[7]; }
if (c[0]) { x q[20]; }
cx q[11], q[6];
cx q[12], q[7];
ccx q[14], q[8], q[21];
cx q[21], q[9];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[14], q[8]; }
if (c[1]) { x q[21]; }
cx q[14], q[13];
ccx q[13], q[9], q[21];
cx q[21], q[8];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[13], q[9]; }
if (c[1]) { x q[21]; }
cx q[14], q[13];
ccx q[13], q[8], q[21];
cx q[21], q[9];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[13], q[8]; }
if (c[1]) { x q[21]; }
cx q[13], q[8];
cx q[14], q[9];
rz(0.22500000000000012) q[5];
cx q[8], q[5];
cx q[6], q[5];
rz(-0.2250000000000001) q[5];
cx q[6], q[5];
cx q[8], q[5];
cx q[8], q[5];
cx q[7], q[5];
rz(-0.22499999999999962) q[5];
cx q[7], q[5];
cx q[8], q[5];
cx q[8], q[5];
cx q[7], q[5];
cx q[6], q[5];
rz(-0.22499999999999987) q[5];
cx q[6], q[5];
cx q[7], q[5];
cx q[8], q[5];
cx q[9], q[5];
rz(-0.6750000000000004) q[5];
cx q[9], q[5];
cx q[9], q[5];
cx q[8], q[5];
cx q[6], q[5];
rz(-0.22500000000000003) q[5];
cx q[6], q[5];
cx q[8], q[5];
cx q[9], q[5];
cx q[9], q[5];
cx q[8], q[5];
cx q[7], q[5];
rz(-0.22499999999999998) q[5];
cx q[7], q[5];
cx q[8], q[5];
cx q[9], q[5];
cx q[9], q[5];
cx q[8], q[5];
cx q[7], q[5];
cx q[6], q[5];
rz(-0.2249999999999998) q[5];
cx q[6], q[5];
cx q[7], q[5];
cx q[8], q[5];
cx q[9], q[5];
ccx q[11], q[12], q[20];
cx q[20], q[10];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[11], q[12]; }
if (c[0]) { x q[20]; }
cx q[11], q[10];
cx q[12], q[10];
ccx q[13], q[12], q[21];
cx q[21], q[11];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[13], q[12]; }
if (c[1]) { x q[21]; }
cx q[14], q[13];
ccx q[13], q[11], q[21];
cx q[21], q[12];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[13], q[11]; }
if (c[1]) { x q[21]; }
cx q[14], q[13];
ccx q[14], q[12], q[21];
cx q[21], q[11];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[14], q[12]; }
if (c[1]) { x q[21]; }
swap q[13], q[14];
ccx q[16], q[17], q[20];
cx q[20], q[15];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[16], q[17]; }
if (c[0]) { x q[20]; }
cx q[16], q[15];
cx q[17], q[15];
ccx q[18], q[17], q[20];
cx q[20], q[16];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[18], q[17]; }
if (c[0]) { x q[20]; }
cx q[19], q[18];
ccx q[18], q[16], q[20];
cx q[20], q[17];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[18], q[16]; }
if (c[0]) { x q[20]; }
cx q[19], q[18];
ccx q[19], q[17], q[20];
cx q[20], q[16];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[19], q[17]; }
if (c[0]) { x q[20]; }
swap q[18], q[19];
ccx q[1], q[2], q[21];
cx q[21], q[0];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[1], q[2]; }
if (c[1]) { x q[21]; }
cx q[1], q[0];
cx q[2], q[0];
ccx q[3], q[2], q[21];
cx q[21], q[1];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[3], q[2]; }
if (c[1]) { x q[21]; }
cx q[4], q[3];
ccx q[3], q[1], q[21];
cx q[21], q[2];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[3], q[1]; }
if (c[1]) { x q[21]; }
cx q[4], q[3];
ccx q[4], q[2], q[21];
cx q[21], q[1];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[4], q[2]; }
if (c[1]) { x q[21]; }
swap q[3], q[4];
ccx q[14], q[7], q[21];
cx q[21], q[6];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[14], q[7]; }
if (c[1]) { x q[21]; }
cx q[14], q[13];
ccx q[13], q[6], q[21];
cx q[21], q[7];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[13], q[6]; }
if (c[1]) { x q[21]; }
cx q[14], q[13];
ccx q[13], q[7], q[21];
cx q[21], q[6];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[13], q[7]; }
if (c[1]) { x q[21]; }
cx q[10], q[5];
cx q[12], q[11];
ccx q[11], q[6], q[20];
cx q[20], q[5];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[11], q[6]; }
if (c[0]) { x q[20]; }
cx q[12], q[11];
ccx q[12], q[7], q[20];
cx q[20], q[5];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[12], q[7]; }
if (c[0]) { x q[20]; }
cx q[11], q[6];
cx q[12], q[7];
ccx q[14], q[8], q[21];
cx q[21], q[9];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[14], q[8]; }
if (c[1]) { x q[21]; }
cx q[14], q[13];
ccx q[13], q[9], q[21];
cx q[21], q[8];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[13], q[9]; }
if (c[1]) { x q[21]; }
cx q[14], q[13];
ccx q[13], q[8], q[21];
cx q[21], q[9];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[13], q[8]; }
if (c[1]) { x q[21]; }
cx q[13], q[8];
cx q[14], q[9];
ccx q[19], q[7], q[20];
cx q[20], q[6];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[19], q[7]; }
if (c[0]) { x q[20]; }
cx q[19], q[18];
ccx q[18], q[6], q[20];
cx q[20], q[7];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[18], q[6]; }
if (c[0]) { x q[20]; }
cx q[19], q[18];
ccx q[18], q[7], q[20];
cx q[20], q[6];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[18], q[7]; }
if (c[0]) { x q[20]; }
cx q[15], q[5];
cx q[17], q[16];
ccx q[16], q[6], q[21];
cx q[21], q[5];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[16], q[6]; }
if (c[1]) { x q[21]; }
cx q[17], q[16];
ccx q[17], q[7], q[21];
cx q[21], q[5];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[17], q[7]; }
if (c[1]) { x q[21]; }
cx q[16], q[6];
cx q[17], q[7];
ccx q[19], q[8], q[20];
cx q[20], q[9];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[19], q[8]; }
if (c[0]) { x q[20]; }
cx q[19], q[18];
ccx q[18], q[9], q[20];
cx q[20], q[8];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[18], q[9]; }
if (c[0]) { x q[20]; }
cx q[19], q[18];
ccx q[18], q[8], q[20];
cx q[20], q[9];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[18], q[8]; }
if (c[0]) { x q[20]; }
cx q[18], q[8];
cx q[19], q[9];
ccx q[4], q[7], q[21];
cx q[21], q[6];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[4], q[7]; }
if (c[1]) { x q[21]; }
cx q[4], q[3];
ccx q[3], q[6], q[21];
cx q[21], q[7];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[3], q[6]; }
if (c[1]) { x q[21]; }
cx q[4], q[3];
ccx q[3], q[7], q[21];
cx q[21], q[6];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[3], q[7]; }
if (c[1]) { x q[21]; }
cx q[0], q[5];
cx q[2], q[1];
ccx q[1], q[6], q[20];
cx q[20], q[5];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[1], q[6]; }
if (c[0]) { x q[20]; }
cx q[2], q[1];
ccx q[2], q[7], q[20];
cx q[20], q[5];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[2], q[7]; }
if (c[0]) { x q[20]; }
cx q[1], q[6];
cx q[2], q[7];
ccx q[4], q[8], q[21];
cx q[21], q[9];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[4], q[8]; }
if (c[1]) { x q[21]; }
cx q[4], q[3];
ccx q[3], q[9], q[21];
cx q[21], q[8];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[3], q[9]; }
if (c[1]) { x q[21]; }
cx q[4], q[3];
ccx q[3], q[8], q[21];
cx q[21], q[9];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[3], q[8]; }
if (c[1]) { x q[21]; }
cx q[3], q[8];
cx q[4], q[9];
ccx q[1], q[2], q[20];
cx q[20], q[0];
h q[20];
c[0] = measure q[20];
if (c[0]) { cz q[1], q[2]; }
if (c[0]) { x q[20]; }
cx q[1], q[0];
cx q[2], q[0];
ccx q[3], q[2], q[21];
cx q[21], q[1];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[3], q[2]; }
if (c[1]) { x q[21]; }
cx q[4], q[3];
ccx q[3], q[1], q[21];
cx q[21], q[2];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[3], q[1]; }
if (c[1]) { x q[21]; }
cx q[4], q[3];
ccx q[4], q[2], q[21];
cx q[21], q[1];
h q[21];
c[1] = measure q[21];
if (c[1]) { cz q[4], q[2]; }
if (c[1]) { x q[21]; }
swap q[3], q[4];
