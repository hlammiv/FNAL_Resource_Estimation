# fixed-node A = 8 and 12 on 4^3 and 6^3 (needs gfmc and psi4_L4.bin, psi4_L6.bin from ed4 in $1)
cd "$1"
for L in 4 6; do for n in 2 3; do A=$((4*n)); ET=$([ $A = 8 ] && echo -30 || echo -44); [ $L = 4 ] && ET=$([ $A = 8 ] && echo -43 || echo -55)
 ./gfmc L=$L n=$n psi4=psi4_L$L.bin walkers=1500 eq=600 opt=60 sr=0.01 vmc=0 beta=0 save=p${A}_L$L.txt > /dev/null 2> o${A}_L$L.log
 ./gfmc L=$L n=$n psi4=psi4_L$L.bin pars=p${A}_L$L.txt walkers=1500 eq=600 vmc=40 beta=1 eqbeta=0.5 ET=$ET reps=5 release=0.05 drel=0.01 nrel=10 seed=$((A+L)) > g${A}_L$L.json 2>/dev/null
done; done
