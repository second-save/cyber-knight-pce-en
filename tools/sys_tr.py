LPROW=lambda pre,n,a,b:'%s<10 %s><09 07> %s:<18 %s 13>/<18 %s 13>'%(pre,n,'LP' if int(n,16)<12 or int(n,16)>=0x28 else 'EP',a,b)
STATS='<0b 0a 0b>  STR  INT  AGI<02><0d 01><10 28><09 07><0b 0a 0d><18 cd 3d 15><18 d3 3d 15><18 d9 3d 15><02><0d 01><10 29><09 07><18 ce 3d 15><18 d4 3d 15><18 da 3d 15><02><0d 01><10 2a><09 07><18 cf 3d 15><18 d5 3d 15><18 db 3d 15><02><0d 01><10 2b><09 07><18 d0 3d 15><18 d6 3d 15><18 dc 3d 15><02><0d 01><10 2c><09 07><18 d1 3d 15><18 d7 3d 15><18 dd 3d 15><02><0d 01><10 2d><09 07><18 d2 3d 15><18 d8 3d 15><18 de 3d 15>'
G0={
3:' Stats',5:STATS,119:STATS,8:' Name',10:'Name:',11:'<0b 14 0b><10 28>',
12:'  Sex:<02> Fem. Male',13:'Abc',14:'Del',15:'Fwd',16:'Bck',17:'End',
26:' Crew   Repair Heal   Career',
27:'<18 42 2e 13><11 01><0d fd><0e ff>Kit<11 00>',28:'<18 43 2e 13><11 01><0d fd><0e ff>Kit<11 00><11 00>',
30:' STR:<18 92 28 22>   INT:<18 93 28 22>   AGI:<18 94 28 22><02>',
31:' Sex:M  Class:',32:' Sex:F  Class:',
33:'Commander',34:'Soldier',35:'Mechanic',36:'Doctor',37:'Scientist',
38:'<02><01>  Skill   LV     EXP    NEXT<02><09 03>Combat<02><09 03>Mech<02><09 03>Medic<02><09 03>Sci.<0e fa><0d 02>',
41:'<0b 0f 05>Weapon<0b 03 12>Field<0b 0f 0d>Option',
42:'Which mechanic?',43:'Repair which?',44:'<10 ff>: no Mech skill<08>',45:'No Repair Kits left!<08>',
46:'<18 dd 2d 22> points repaired!<08>',47:"It's as good as new!<08>",
48:LPROW('<0b 0c 0a>','00','1b 2d','24 2d'),49:LPROW('<0b 0c 11>','01','1c 2d','25 2d'),50:LPROW('<0b 0c 18>','02','1d 2d','26 2d'),
51:LPROW('<0b 0c 0c>','0c','a8 2d','a3 2d'),52:LPROW('<0b 0c 13>','0d','a9 2d','a4 2d'),53:LPROW('<0b 0c 1a>','0e','aa 2d','a5 2d'),
55:'Which doctor?',56:'Heal whom?',57:'<10 ff>: no Doctor skill<08>',58:'No Cure Kits left!<08>',
59:'<18 dd 2d 22> points healed!<08>',60:'Nothing to heal here!<08>',
61:LPROW('','00','1b 2d','24 2d'),62:LPROW('','01','1c 2d','25 2d'),63:LPROW('','02','1d 2d','26 2d'),
64:LPROW('','0c','a8 2d','a3 2d'),65:LPROW('','0d','a9 2d','a4 2d'),66:LPROW('','0e','aa 2d','a5 2d'),
110:LPROW('','00','1b 2d','24 2d'),111:LPROW('','01','1c 2d','25 2d'),112:LPROW('','02','1d 2d','26 2d'),
113:LPROW('','0c','a8 2d','a3 2d'),114:LPROW('','0d','a9 2d','a4 2d'),115:LPROW('','0e','aa 2d','a5 2d'),
67:'<0b 03 06>Repair<18 42 2e 13><0b 03 08>Cure  <18 43 2e 13><0b 04 04> Kits  <0b 12 05> Items   <0b 02 0b> Treasure  ',
69:'<10 ff> is dead.<08>',
70:LPROW('','28','36 2e','3c 2e'),71:LPROW('','29','37 2e','3d 2e'),72:LPROW('','2a','38 2e','3e 2e'),
73:LPROW('','2b','39 2e','3f 2e'),74:LPROW('','2c','3a 2e','40 2e'),75:LPROW('','2d','3b 2e','41 2e'),
76:"<0c><10 28>'s Clone Code?",77:'<0c><06 1c>Clone culture failed.<08>',
78:'<0c><06 1c>This code cannot<02>restore <10 28>.<08>',79:"<0c><10 28>'s Clone Code:",
80:'<0c>Write it down!',81:'<0c>Clone restored!',
82:'<0c><06 2f><10 3b> is<02>not formatted.<08><0c>Format the<02><10 3b>?',
83:'<0c><10 3b><02>will not be used.<08>',
84:'<0c><06 2f>Delete the file<02><13 f2 2f>?',
85:'<0c><06 2f>The Cyber Knight clone<02>file is damaged.<08><0c>Please check the<02><10 3b>.<08><0c>Create a new Cyber<02>Knight clone file?',
86:'<0c><06 2f>Not enough <10 3b>.<02>Delete a file?',
87:'<0c><06 2f>Error reading<02><10 3b>.<08><0c>Please check the<02><10 3b>.<08>',
88:'<0c><06 2f>Error writing<02><10 3b>.<08><0c>Please check the<02><10 3b>.<08>',
89:'<0c>Save to <10 3b>.<02>Choose a slot.',90:'<0c>Load from <10 3b>.<02>Choose a code.',
92:' -> <10 28><09 0a> <13 00 2f>',
93:'<0d 04>Name   Time (Mdna)<02> #1 ------ --:--:--.--:--<02> #2 ------ --:--:--.--:--<02> #3 ------ --:--:--.--:--<02> #4 ------ --:--:--.--:--<02>',
94:'<0b 07 ff><13 e0 2f><09 0a> <13 00 2f>',
95:'<0c><06 1c>Clone Code load<02>cancelled.<08>',96:'<0c><06 1c>Clone Code save<02>cancelled.<08>',97:'<0c><06 1b>Clone Code save<02>complete.<08>',
98:'<0c>No <10 3b>.<02>....Go buy one!!!<08>',99:' -> ------ --:--:--.--:--<02>',
100:' New Game<02> Continue<02> Clone<02> Options',101:' Backup<02> Code',102:' Text Spd<02> Sound',
103:'  Slow Mid  Fast Max',104:'  Ster. Mono',117:'<0c>Please check the<02><10 3b>.<08>',118:' ------ --:--:--.--:--<02>',
}
G2={
3:' Fight<02> Flee',5:' Attack<02> Defend<02> Option<02> Equip',6:' Weapon<02> Field',
19:'<10 ff> gained <17> points.',
20:'<06 1b><10 ff>: Combat Lv <18 dd 2d 00>!',21:'<06 1b><10 ff>: Mech Lv <18 dd 2d 00>!',
22:'<06 1b><10 ff>: Medic Lv <18 dd 2d 00>!',23:'<06 1b><10 ff>: Science Lv <18 dd 2d 00>!',
36:'<0b 09 ff>Atk',37:'<0b 09 ff>Def',38:'<0b 09 ff>Opt',39:'<0b 09 ff>Fld',
40:'<0b 02 18>Dmg:<18 c4 2d 00> <10 ff>',41:'<0b 0e 17>Dmg:<18 db 2d 00> <10 ff>',42:'<0b 0e 19>Dmg:<18 dc 2d 00> <10 ff>',
43:'<10 30>: Enemy contact!!<03>  Scanning.',44:'<10 30>: Enemy scan report',
45:'<03>Code: <10 ff> x <18 c5 2d 00><09 1a>',
46:'<11 0e><0c><06 39><04 0a><06 39><04 0a><06 39><04 0a><0e 02><0d 05>MICA message!!<04 1e><0c><06 39><04 0a><06 39><04 0a><06 39><04 0a><0e 02><0d 05>MICA message!!<04 3c><0c><11 00>',
47:'<0b 02 18> <10 ff> defeated!',48:'<0b 08 17> <10 ff> has died!',49:'<0b 08 19> <10 ff> was destroyed!',
51:"<11 04><03><10 00>'s team wiped out!<1c 02><0c><02><10 00>'s mission failed..<1c 04><11 00>",
52:'<11 02><03>Enemy unit wiped out!<1c 02><11 00>',
53:"It's past 5, so they left.",54:'<03><10 1f>: OK! Home to bed!!<1c 02>',
55:"<03><10 28>'s team can't escape!!",56:'<10 ff> fled in fear.',
59:'<11 01><0b 05 04> Wreck <0b 13 05> Carrier <11 00>',
60:'Loot from <10 ff>:<02>',
62:'<02><0d 02><10 ff>: target is dead!<02>',63:"<03><10 ff> can't attack!<02>",64:'<03><10 ff> has no weapon!<02>',
65:'<03><10 ff> missed!<02>',66:'<0d 03><0e 02><10 ff> raised a Field.<02>',67:'<03><10 ff> is defending.<02>',
}

def _lp(y,n,a): return '<0b 17 %02x><10 %s><0b 17 %02x> LP  <18 %s 13>'%(y,n,y+1,a)
def _ep(y,a): return '<0b 17 %02x> EP  <18 %s 13>'%(y,a)
_R=[_lp(6,'00','1b 2d'),_lp(0xb,'01','1c 2d'),_lp(0x10,'02','1d 2d'),_ep(8,'a8 2d'),_ep(0xd,'a9 2d'),_ep(0x12,'aa 2d')]
G2.update({8:''.join(_R),12:_R[0],13:_R[1],14:_R[2],15:_R[3],16:_R[4],17:_R[5]})
EN3='Bigfoot,Sasquatch,Wendigo,Mandrake,Alraune,Salamander,Tatzelwurm,Night-gaunt,Dullahan,Harpy,Yuwoki,Simurgh,Gremlin,Fifinella,Spandule,Jabberwock,Catoblepas,Gancanagh,Sheoque,Merrow,Leanan Sidhe,Banshee,Zaratan,Bahamut,Scylla,Typhon,Minaton,Gorgon,Fear Gorta,Fear Dearg,Ganesha,Chaugnar,Brownie,Cluricaun,Leprechaun,Rakshasa,Juggernaut,Kraken,Ghatanothoa,BerserkQueen,Gizmo,Wisp,Blue Wisp,Sand Crawler,Rock Crawler,Pyroworm,Blob,Silicony,Devil Eye,Evil Eye,Quadceratops,Megaceratops,Daimosaurus,Arachnosaur,Rept. Scout,Rept. Reaver,Rept. Royal,PirateGunner,Pirate Head,Pirate King'.split(',')
G3={i+1:n for i,n in enumerate(EN3)}
W4='Ray Gun,LaserRifle,Ray Blade,PulseLaser,HyperLaser,Plasma Gun,Plas Rifle,PlasCannon,Heat Gun,F. Blaster,Nova Flame,HandVulcan,H. Missile,K. Buster,S. Blaster,Grenade L.,Napalm L.,Rocket L.,Msl Pod S,Msl Pod M,Msl Pod L,Multi-Pod,Disintegr.,AntiP Beam,GammaLaser,Nega-Ball,MachineGun,Imp.Cannon,MasherClaw,Acid Shot'.split(',')
D4='A pistol firing lasers|A rifle firing lasers|A blade of laser energy|Rapid-fire laser rifle|High-power laser cannon|Pistol firing hot plasma|Rifle firing hot plasma|Superhot plasma cannon|Compact flamethrower|Hydrogen flamethrower|Spews fusion flames|One-handed machine gun|Gun firing small rockets|Shocks whatever it hits|Fires ultrasonic waves|Fires small bombs|Fires hot napalm shells|Rapid-fire rockets|Fires small missiles|Fires medium missiles|Fires large missiles|Fires MIRV missiles|Breaks down atoms|Antiproton annihilator|Fires a gamma-ray laser|Erases matter on contact|Machine gun|Hypervelocity cannon|Claws for melee combat|Sprays strong acid'.split('|')
G4={i+1:n for i,n in enumerate(W4)}
G4.update({81+i:n for i,n in enumerate(D4)})
G4.update({37:'Shd',38:'Arm',39:'Leg',40:'No spare!',41:'WaveJammer',42:'MHD Field',43:'L.Deflect',44:'M.Deflect',45:'E-Barrier',46:'Inertia F.',47:'BlackGlobe',
53:'<11 01><0b 04 12> Stock<0b 13 05> Pocket <11 00>',54:'<11 01><0b 04 12> Stock<0b 11 03> Module   <11 00>',55:'<11 01><0b 04 12> Stock<0b 12 05> Module   <11 00>',
112:'Option',113:'Field',114:'Impact',115:'Laser',116:'Beam',117:'Heat',
121:'Jams missile guidance',122:'Magnetism repels plasma',123:'Bends lasers away',124:'Reflects lasers',125:'Destroys missiles',126:'Stops missiles cold',127:'Gravity wall blocks all',
128:'Shoot',129:'Melee',131:'Missile hit rate -90%',132:'Beam damage -90%',133:'Laser hit rate -100%',134:'Laser damage -90%',135:'Impact damage -50%',136:'Impact damage -100%',137:'Laser/Beam/Heat -100%'})
L6="""AD2352.11.21|SS Swordfish|Acting Capt. <10 28>'s log|Our starship Swordfish was|ambushed by space pirates|during an operation.|The fierce battle left the|Swordfish badly damaged.|Engine damage cut our power;|we couldn't outrun them.|Knowing the risk, I ordered|the Jump Drive engaged. It|was our last chance.|The result was a misjump.|The Swordfish was thrown|out near an unknown planet,|far from familiar space.|We seem to be somewhere|near the galactic core.|Earth is 8500 parsecs away.|Many of the crew were lost,|including our commanding|officer, Captain Dnieprov.|The Clone Codes kept in the|Medical Room are destroyed;|they cannot be cloned back.|Only 23 of us survive.|Only six, counting myself,|can pilot Battle Modules.|Luckily the main computer,|MICA is intact. We can fly.|But the Jump Generator's|Monopole Coil is broken.|We cannot make a Jump.|Slower than light, it would|take us tens of millennia|to reach Earth.|Can we even survive out|here on our own?""".split('|')
G6={8+i:t.replace(';',',') for i,t in enumerate(L6)}; G6[48]='Can we ever return home...?'
L7a=["Date unknown","SS Swordfish","Acting Capt. <10 28>'s log"]
L7b="""The starship Swordfish has|finished her long voyage.|For us it was a matter of|months. How much time has|passed on Earth, I wonder...|And what shock and turmoil|will the knowledge and tech|we carry bring the world?|There may be an ugly fight|over the new weapons.|It might even become the|spark of a new war.|Beside Mentana, who has|lived ten billion years,|mankind is a newborn child.|To outgrow our childish|strife and evolve further,|we have a long road ahead.|As Mentana said, our battle|is not over yet.""".split('|')
G7={9+i:t for i,t in enumerate(L7a)}; G7.update({13+i:t for i,t in enumerate(L7b)})
TR={0:G0,2:G2,3:G3,4:G4,6:G6,7:G7}
