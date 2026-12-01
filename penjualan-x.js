// Tambahan dashboard Penjualan: tren bulanan per petugas (tab Petugas) + inject per validity (tab Stok)
// Data: SURYA "Penjualan Bulanan per Petugas", "Inject Bulanan", "MoM per Validity". Ganti objek X untuk update.
const X={"cut":30,"mon":["Jan","Feb","Mar","Apr","Mei","Jun","Jul","Ags","Sep","Okt","Nov"],"TM":[212811,211814,218704,193844,202838,213662,220070,216644,228830,273039,198803],"TI":[291328,324822,169558,251850,210150,250050,265585,276559,255150,215415,158883],"PM":{"AFIF ALWAN SYAHRIDHO":[0,0,0,0,0,0,0,0,0,0,12062],"AHMAD SYARIF RAMBE":[21501,17763,17146,15921,14401,13960,14658,11630,12421,11870,13404],"ASMAN BAGAN BATU":[10361,5702,2358,6869,17849,12752,7548,83671,101377,129913,49463],"BO BAGAN BATU":[0,0,0,0,0,0,0,0,0,0,0],"CS BAGAN BATU":[10001,8255,10633,7850,7470,9115,8140,8724,6914,10112,8133],"DS - AFIF ALWAN SYAHRIDO":[0,0,0,0,0,0,0,276,0,0,0],"DS - AGUS DWI SETIAWAN":[0,0,0,0,0,0,0,0,223,85,129],"DS - ASTRID MAWARDAH":[0,0,0,0,0,0,0,0,254,293,375],"DS - QUR'ANI SIFA WULANDARI":[0,0,0,0,0,0,0,500,547,373,217],"DS - RASYA SALSABILLA":[0,0,0,0,0,0,0,347,556,619,504],"DS - SEFTIA ALYA LESTARI":[0,0,0,0,0,0,0,200,210,440,390],"DS BAGAN BATU":[270,432,409,477,1037,1110,1330,96,0,0,0],"GUSTI EDWIN":[22304,23180,19919,22042,20012,23779,22713,18310,16520,18851,15914],"HELPER - AFIF ALWAN SYAHRIDHO":[0,0,0,0,0,0,0,0,0,0,0],"HELPER - TENGKU MHD. SOBBRY AMRI":[0,0,0,0,0,0,0,0,0,0,0],"HERMAN SYAHPUTRA HARAHAP":[0,0,0,0,0,0,0,0,0,0,5380],"KHOIRUL IHSAN HARAHAP":[21528,21568,23242,21826,19824,20089,21297,20691,17832,19259,18916],"MULKAN AZHAR":[33471,34707,27494,30739,32522,37338,33705,20401,23529,21982,24317],"RINALDI AL ISLAMI":[29887,27852,34627,21405,26925,27912,29920,23962,23612,21010,1087],"RIO PRANATA DANI":[18667,28434,32756,25722,17024,18220,30411,19988,13387,16429,21728],"TEGUH ARIWIBOWO":[44821,43921,50120,40993,45774,49387,50348,7848,11448,21803,19822],"TENGKU MUHAMMAD SOBRY AMRI":[0,0,0,0,0,0,0,0,0,0,6962]},"INJ":{"UNLIMITED 24 JAM":[0,0,0,0,0,0,0,0,0,105,0],"UNLIMITED 48 JAM":[0,0,0,0,0,0,0,0,0,105,0],"1 HARI":[600,2100,600,2400,3750,6000,4965,4144,3150,9000,6601],"2 HARI":[49800,76842,59400,96000,60000,73800,73490,64293,39000,49200,11400],"3 HARI":[131795,91431,96050,98400,96600,125400,91800,125276,145974,88744,83401],"5 HARI":[103209,150025,12308,51000,46800,41100,89700,79084,62826,67961,54301],"7 HARI":[5774,3500,1200,3600,2700,3600,5360,3612,4200,300,3150],"14 HARI":[0,0,0,0,0,0,0,150,0,0,0],"28 HARI":[0,0,0,450,300,150,270,0,0,0,30],"30 HARI":[150,924,0,0,0,0,0,0,0,0,0]},"SV":{"m1":{"1D":4938,"2D":21457,"3D":116171,"5D":57568,"7D":1562,"28D":292,"U24":0,"U48":0},"mtd":{"1D":6073,"2D":17529,"3D":56114,"5D":49708,"7D":1581,"28D":10,"U24":7,"U48":29},"d":21},"SOHV":{"d":29,"ad":28,"sisa":1,"rows":[["AFIF ALWAN SYAHRIDHO",1,221,166,55,120,46,"KURANG KURANG 46 PCS"],["AFIF ALWAN SYAHRIDHO",2,6026,5427,599,151,5276,"KURANG KURANG 5,276 PCS"],["AFIF ALWAN SYAHRIDHO",3,10405,4865,5540,450,4415,"KURANG KURANG 4,415 PCS"],["AFIF ALWAN SYAHRIDHO",5,7824,2894,4930,438,2456,"KURANG KURANG 2,456 PCS"],["AFIF ALWAN SYAHRIDHO",7,576,256,320,210,46,"KURANG KURANG 46 PCS"],["AFIF ALWAN SYAHRIDHO",28,34,27,7,3,24,"KURANG KURANG 24 PCS"],["AHMAD SYARIF RAMBE",1,166,0,176,150,0,"AMAN TARGET TERCAPAI · SISA STOK 150 PCS"],["AHMAD SYARIF RAMBE",2,7335,6190,1145,160,6030,"KURANG KURANG 6,030 PCS"],["AHMAD SYARIF RAMBE",3,6687,3404,3283,410,2994,"KURANG KURANG 2,994 PCS"],["AHMAD SYARIF RAMBE",5,9759,3079,6680,933,2146,"KURANG KURANG 2,146 PCS"],["AHMAD SYARIF RAMBE",7,178,133,45,50,83,"KURANG KURANG 83 PCS"],["AHMAD SYARIF RAMBE",28,81,81,0,10,71,"KURANG KURANG 71 PCS"],["GUSTI EDWIN",1,410,0,1186,75,0,"AMAN TARGET TERCAPAI · SISA STOK 75 PCS"],["GUSTI EDWIN",2,1278,874,404,85,789,"KURANG KURANG 789 PCS"],["GUSTI EDWIN",3,25911,17578,8333,540,17038,"KURANG KURANG 17,038 PCS"],["GUSTI EDWIN",5,4463,0,4748,1046,0,"AMAN TARGET TERCAPAI · SISA STOK 1,046 PCS"],["GUSTI EDWIN",7,349,221,128,209,12,"KURANG KURANG 12 PCS"],["GUSTI EDWIN",28,0,0,0,10,0,"AMAN TARGET BELUM DIATUR · SISA STOK 10 PCS"],["HERMAN SYAHPUTRA HARAHAP",1,45,0,60,90,0,"AMAN TARGET TERCAPAI · SISA STOK 90 PCS"],["HERMAN SYAHPUTRA HARAHAP",2,4508,3818,690,60,3758,"KURANG KURANG 3,758 PCS"],["HERMAN SYAHPUTRA HARAHAP",3,9439,8714,725,475,8239,"KURANG KURANG 8,239 PCS"],["HERMAN SYAHPUTRA HARAHAP",5,3905,945,2960,640,305,"KURANG KURANG 305 PCS"],["HERMAN SYAHPUTRA HARAHAP",7,0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["HERMAN SYAHPUTRA HARAHAP",28,0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["KHOIRUL IHSAN HARAHAP",1,34,0,40,110,0,"AMAN TARGET TERCAPAI · SISA STOK 110 PCS"],["KHOIRUL IHSAN HARAHAP",2,1206,687,519,101,586,"KURANG KURANG 586 PCS"],["KHOIRUL IHSAN HARAHAP",3,7585,2515,5070,770,1745,"KURANG KURANG 1,745 PCS"],["KHOIRUL IHSAN HARAHAP",5,9414,0,10809,805,0,"AMAN TARGET TERCAPAI · SISA STOK 805 PCS"],["KHOIRUL IHSAN HARAHAP",7,140,60,80,65,0,"AMAN CUKUP 1.08 HARI"],["KHOIRUL IHSAN HARAHAP",28,9,8,1,5,3,"KURANG KURANG 3 PCS"],["MULKAN AZHAR",1,575,0,3229,0,0,"AMAN TARGET TERCAPAI · SISA STOK 0 PCS"],["MULKAN AZHAR",2,8316,1436,6880,320,1116,"KURANG KURANG 1,116 PCS"],["MULKAN AZHAR",3,15178,7948,7230,0,7948,"KURANG KURANG 7,948 PCS"],["MULKAN AZHAR",5,6119,2475,3644,509,1966,"KURANG KURANG 1,966 PCS"],["MULKAN AZHAR",7,873,0,1081,114,0,"AMAN TARGET TERCAPAI · SISA STOK 114 PCS"],["MULKAN AZHAR",28,0,0,0,10,0,"AMAN TARGET BELUM DIATUR · SISA STOK 10 PCS"],["RINALDI AL ISLAMI",1,271,271,0,0,271,"KURANG KURANG 271 PCS"],["RINALDI AL ISLAMI",2,1586,1506,80,0,1506,"KURANG KURANG 1,506 PCS"],["RINALDI AL ISLAMI",3,19837,19457,380,0,19457,"KURANG KURANG 19,457 PCS"],["RINALDI AL ISLAMI",5,12646,12106,540,0,12106,"KURANG KURANG 12,106 PCS"],["RINALDI AL ISLAMI",7,421,386,35,0,386,"KURANG KURANG 386 PCS"],["RINALDI AL ISLAMI",28,25,25,0,0,25,"KURANG KURANG 25 PCS"],["RIO PRANATA DANI",1,36,0,1615,350,0,"AMAN TARGET TERCAPAI · SISA STOK 350 PCS"],["RIO PRANATA DANI",2,724,0,2199,545,0,"AMAN TARGET TERCAPAI · SISA STOK 545 PCS"],["RIO PRANATA DANI",3,1528,0,4234,810,0,"AMAN TARGET TERCAPAI · SISA STOK 810 PCS"],["RIO PRANATA DANI",5,8087,0,12575,950,0,"AMAN TARGET TERCAPAI · SISA STOK 950 PCS"],["RIO PRANATA DANI",7,145,46,99,190,0,"OVER CUKUP 4.13 HARI · TAHAN PENAMBAHAN"],["RIO PRANATA DANI",28,33,15,18,0,15,"KURANG KURANG 15 PCS"],["TEGUH ARIWIBOWO",1,133,0,665,248,0,"AMAN TARGET TERCAPAI · SISA STOK 248 PCS"],["TEGUH ARIWIBOWO",2,17716,14612,3104,389,14223,"KURANG KURANG 14,223 PCS"],["TEGUH ARIWIBOWO",3,37499,26639,10860,3057,23582,"KURANG KURANG 23,582 PCS"],["TEGUH ARIWIBOWO",5,883,0,2644,637,0,"AMAN TARGET TERCAPAI · SISA STOK 637 PCS"],["TEGUH ARIWIBOWO",7,0,0,32,268,0,"AMAN TARGET BELUM DIATUR · SISA STOK 268 PCS"],["TEGUH ARIWIBOWO",28,0,0,22,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["TENGKU MUHAMMAD SOBRY AMRI",1,0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["TENGKU MUHAMMAD SOBRY AMRI",2,11208,7036,4172,628,6408,"KURANG KURANG 6,408 PCS"],["TENGKU MUHAMMAD SOBRY AMRI",3,23103,21481,1622,778,20703,"KURANG KURANG 20,703 PCS"],["TENGKU MUHAMMAD SOBRY AMRI",5,1765,1297,468,132,1165,"KURANG KURANG 1,165 PCS"],["TENGKU MUHAMMAD SOBRY AMRI",7,0,0,68,82,0,"AMAN TARGET BELUM DIATUR · SISA STOK 82 PCS"],["TENGKU MUHAMMAD SOBRY AMRI",28,0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"]]},"SOHS":{"d":29,"ad":28,"sisa":1,"rows":[["AFIF ALWAN SYAHRIDHO","3GB",0,0,227,19,0,"AMAN TARGET BELUM DIATUR · SISA STOK 19 PCS"],["AFIF ALWAN SYAHRIDHO","5GB",0,0,86,14,0,"AMAN TARGET BELUM DIATUR · SISA STOK 14 PCS"],["AFIF ALWAN SYAHRIDHO","7GB",0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["AFIF ALWAN SYAHRIDHO","10GB",0,0,0,11,0,"AMAN TARGET BELUM DIATUR · SISA STOK 11 PCS"],["AHMAD SYARIF RAMBE","3GB",0,0,163,58,0,"AMAN TARGET BELUM DIATUR · SISA STOK 58 PCS"],["AHMAD SYARIF RAMBE","5GB",0,0,232,18,0,"AMAN TARGET BELUM DIATUR · SISA STOK 18 PCS"],["AHMAD SYARIF RAMBE","7GB",0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["AHMAD SYARIF RAMBE","10GB",0,0,10,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["GUSTI EDWIN","3GB",0,0,131,50,0,"AMAN TARGET BELUM DIATUR · SISA STOK 50 PCS"],["GUSTI EDWIN","5GB",0,0,31,69,0,"AMAN TARGET BELUM DIATUR · SISA STOK 69 PCS"],["GUSTI EDWIN","7GB",0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["GUSTI EDWIN","10GB",0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["HERMAN SYAHPUTRA HARAHAP","3GB",0,0,59,11,0,"AMAN TARGET BELUM DIATUR · SISA STOK 11 PCS"],["HERMAN SYAHPUTRA HARAHAP","5GB",0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["HERMAN SYAHPUTRA HARAHAP","7GB",0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["HERMAN SYAHPUTRA HARAHAP","10GB",0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["KHOIRUL IHSAN HARAHAP","3GB",0,0,122,41,0,"AMAN TARGET BELUM DIATUR · SISA STOK 41 PCS"],["KHOIRUL IHSAN HARAHAP","5GB",0,0,15,30,0,"AMAN TARGET BELUM DIATUR · SISA STOK 30 PCS"],["KHOIRUL IHSAN HARAHAP","7GB",0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["KHOIRUL IHSAN HARAHAP","10GB",0,0,2,8,0,"AMAN TARGET BELUM DIATUR · SISA STOK 8 PCS"],["MULKAN AZHAR","3GB",0,0,219,46,0,"AMAN TARGET BELUM DIATUR · SISA STOK 46 PCS"],["MULKAN AZHAR","5GB",0,0,55,30,0,"AMAN TARGET BELUM DIATUR · SISA STOK 30 PCS"],["MULKAN AZHAR","7GB",0,0,0,4,0,"AMAN TARGET BELUM DIATUR · SISA STOK 4 PCS"],["MULKAN AZHAR","10GB",0,0,6,4,0,"AMAN TARGET BELUM DIATUR · SISA STOK 4 PCS"],["RINALDI AL ISLAMI","3GB",0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["RINALDI AL ISLAMI","5GB",0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["RINALDI AL ISLAMI","7GB",0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["RINALDI AL ISLAMI","10GB",0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["RIO PRANATA DANI","3GB",0,0,291,32,0,"AMAN TARGET BELUM DIATUR · SISA STOK 32 PCS"],["RIO PRANATA DANI","5GB",0,0,134,11,0,"AMAN TARGET BELUM DIATUR · SISA STOK 11 PCS"],["RIO PRANATA DANI","7GB",0,0,4,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["RIO PRANATA DANI","10GB",0,0,10,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["TEGUH ARIWIBOWO","3GB",0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["TEGUH ARIWIBOWO","5GB",0,0,200,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["TEGUH ARIWIBOWO","7GB",0,0,35,109,0,"AMAN TARGET BELUM DIATUR · SISA STOK 109 PCS"],["TEGUH ARIWIBOWO","10GB",0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["TENGKU MUHAMMAD SOBRY AMRI","3GB",0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"],["TENGKU MUHAMMAD SOBRY AMRI","5GB",0,0,38,62,0,"AMAN TARGET BELUM DIATUR · SISA STOK 62 PCS"],["TENGKU MUHAMMAD SOBRY AMRI","7GB",0,0,35,15,0,"AMAN TARGET BELUM DIATUR · SISA STOK 15 PCS"],["TENGKU MUHAMMAD SOBRY AMRI","10GB",0,0,0,0,0,"AMAN TARGET BELUM DIATUR · SISA STOK 0 PCS"]]},"SVM":{"UNLIMITED 24 JAM":[0,0,0,0,0,0,0,0,0,15,7],"UNLIMITED 48 JAM":[0,0,0,0,0,0,0,0,0,15,29],"1 HARI":[2788,2003,2065,1740,1753,1767,1700,3159,2178,7498,5529],"2 HARI":[37671,63011,48282,65559,61204,64598,61970,68580,55079,28585,16423],"3 HARI":[100741,104113,122912,85650,98115,107701,112196,100406,115350,149698,52122],"5 HARI":[67232,39984,41024,38574,38805,36445,40755,41618,52159,84563,46610],"7 HARI":[3671,1884,1835,2002,2706,2840,3331,2743,3938,2294,1476],"14 HARI":[323,312,2151,68,0,0,0,0,0,0,0],"28 HARI":[0,0,0,0,0,50,118,138,126,371,10],"30 HARI":[385,506,435,251,255,261,0,0,0,0,0]},"SGF":{"d":29,"c":["REGULER SEGEL PV SEGEL","REGULER 1 HARI 5GB/1hari","REGULER 1 HARI 7GB/24Jam (revamp)","REGULER 2 HARI 7GB/2hari","REGULER 3 HARI 5GB/3hari","REGULER 3 HARI 7GB/3hari (new varian)","REGULER 5 HARI 7GB/5hari (revamp)","REGULER 5 HARI 9GB/5hari (revamp)","REGULER 5 HARI 11GB/5hari (revamp)","REGULER 7 HARI 7GB/7hari (revamp)","REGULER 7 HARI 11GB/7hari (revamp)","REGULER 28 HARI 10GB/28hari","REGULER 28 HARI 15GB/28hari","REGULER 28 HARI 18GB/28hari","BYU SEGEL PV BYU SEGEL","BYU UNLIMITED 24 JAM UNLIMITED 24 JAM","BYU UNLIMITED 48 JAM UNLIMITED 48 JAM","BYU 1 HARI BYU 3GB/1hari","BYU 2 HARI BYU 8GB/2hari","BYU 2 HARI BYU 12GB/2hari","BYU 3 HARI BYU 6GB/3hari","BYU 3 HARI BYU 9GB/3hari","BYU 5 HARI BYU 7.5GB/5hari","BYU 5 HARI BYU 10GB/5hari","BYU 7 HARI BYU 7.5GB/7hari","BYU 7 HARI BYU 10GB/7hari","BYU 14 HARI BYU 9GB/14hari","SA SEGEL PERDANA SEGEL BYU","SA SEGEL PERDANA SEGEL SIMPATI","SA SA SA 3GB","SA SA SA 5GB","SA SA SA 7GB","SA SA SA 10GB","SA SA SA 15GB","SA SA SA BYU 3GB","SA SA SA BYU 5GB"],"rows":[["AFIF ALWAN SYAHRIDHO",[0,0,120,151,0,450,438,0,0,50,160,0,0,3,0,15,9,0,0,0,0,0,15,0,0,0,0,0,0,19,14,0,11,0,8,5]],["AHMAD SYARIF RAMBE",[0,0,150,160,0,410,933,0,0,50,0,0,0,10,0,10,0,5,0,0,10,0,0,0,0,0,0,0,0,58,18,0,0,0,0,5]],["ASMAN BAGAN BATU",[0,0,0,0,0,714,1200,0,0,0,0,0,0,20,0,0,0,0,0,0,20,0,0,0,0,0,0,0,0,112,100,0,0,0,155,0]],["BO BAGAN BATU",[128454,0,0,0,0,0,0,0,0,0,0,0,0,0,9715,0,0,0,0,0,0,0,0,0,0,0,0,1800,1138,0,0,0,0,0,0,0]],["CS BAGAN BATU",[0,0,0,110,0,75,230,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]],["DS - AGUS DWI SETIAWAN",[0,0,0,0,0,0,5,0,0,0,11,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,10,0,0,0,0,0,0]],["DS - ASTRID MAWARDAH",[0,0,0,30,0,0,15,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,8,0,0,0,0,0,10]],["DS - QUR'ANI SIFA WULANDARI",[0,0,0,24,0,0,7,0,0,0,10,0,0,0,0,0,0,0,4,0,0,0,0,0,0,0,0,0,0,13,0,0,0,0,8,10]],["DS - RASYA SALSABILLA",[0,0,0,28,0,0,23,0,0,0,0,0,0,0,0,0,0,0,11,0,0,0,0,0,0,0,0,0,0,11,10,0,0,0,9,10]],["DS - SEFTIA ALYA LESTARI",[0,0,0,42,0,0,61,0,0,0,0,0,0,0,0,0,0,0,5,0,0,0,0,0,0,0,0,0,0,17,10,0,0,0,2,10]],["GUSTI EDWIN",[0,0,75,85,0,540,1046,0,0,50,159,0,0,10,0,9,0,9,0,0,0,0,38,0,0,0,0,0,0,50,69,0,0,0,56,10]],["HERMAN SYAHPUTRA HARAHAP",[0,0,90,60,0,475,640,0,0,0,0,0,0,0,0,0,0,0,10,0,0,0,0,10,0,0,0,0,0,11,0,0,0,0,5,6]],["KHOIRUL IHSAN HARAHAP",[0,0,110,101,0,770,805,0,0,35,30,0,0,5,0,10,10,9,0,0,0,4,0,0,0,0,0,0,0,41,30,0,8,0,24,5]],["MULKAN AZHAR",[0,0,0,320,0,0,509,0,0,50,64,0,0,10,0,15,15,9,0,0,0,0,0,90,8,0,0,0,0,46,30,4,4,0,83,55]],["RIO PRANATA DANI",[0,0,350,545,0,810,950,0,0,50,140,0,0,0,0,0,0,0,0,0,0,0,0,20,0,0,0,0,0,32,11,0,0,0,50,29]],["TEGUH ARIWIBOWO",[0,0,248,389,0,3057,287,245,105,0,268,0,0,0,0,0,0,0,0,0,0,0,34,58,0,0,0,0,0,0,0,109,0,0,26,0]],["TENGKU MUHAMMAD SOBRY AMRI",[0,0,0,628,0,778,132,0,0,0,82,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,62,15,0,0,0,0]]]}};
(function(){const NB=window.TAPSEL&&TAPSEL!=="BBT";
  // Tren bulanan & inject per TAP (data-tap-mx.js); ALL = jumlah 3 TAP
  (function(){const M=window.TAPMX;if(!M)return;const ks=(window.TAPSEL&&TAPSEL!=="ALL")?[TAPSEL]:["BBT","BAA","UJT"],q=ks.map(k=>M[k]).filter(Boolean);if(!q.length)return;
    const sa=(a,b)=>a.map((v,i)=>v+(b[i]||0)),mg=(f)=>{const o={};q.forEach(t=>Object.entries(t[f]).forEach(([n,a])=>{o[n]=o[n]?sa(o[n],a):a.slice()}));return o};
    X.cut=M.cut;X.TM=q.map(t=>t.TM).reduce(sa);X.TI=q.map(t=>t.TI).reduce(sa);X.PM=mg('PM');X.INJ=mg('INJ');X.SVM=mg('SVM');
    const sv=(g)=>{const o={};q.forEach(t=>Object.entries(t.SV[g]).forEach(([k,v])=>o[k]=(o[k]||0)+v));return o};X.SV={m1:sv('m1'),mtd:sv('mtd'),d:M.cut}})();
  if(NB){ // BAA/UJT/ALL: hanya Stock on Hand (SURYA per TAP); fitur lain khusus BBT
    if(!window.TAPJ)return;const ks=TAPSEL==="ALL"?["BAA","UJT"]:[TAPSEL],src=ks.map(k=>TAPJ[k]).filter(q=>q&&q.SOHV);
    if(!src.length)return;const b0={SOHV:X.SOHV,SOHS:X.SOHS};
    ['SOHV','SOHS'].forEach(f=>{const l=src.map(q=>q[f]).filter(Boolean);if(TAPSEL==="ALL"&&b0[f])l.unshift(b0[f]);
      if(l.length)X[f]={d:l[0].d,ad:l[0].ad,sisa:l[0].sisa,rows:[].concat(...l.map(v=>v.rows))}});
    const sg=src.map(q=>q.SGF).filter(Boolean);if(TAPSEL==="ALL"&&X.SGF)sg.unshift(X.SGF);
    if(sg.length){const c=[];sg.forEach(g=>g.c.forEach(n=>{if(!c.includes(n))c.push(n)}));
      X.SGF={d:sg[sg.length-1].d,c,rows:[].concat(...sg.map(g=>g.rows.map(([sf,v])=>[sf,c.map(n=>{const i=g.c.indexOf(n);return i<0?0:v[i]})])))}}else X.SGF=null}
  const nf=v=>Math.round(v).toLocaleString('id-ID');
  const kf=v=>Math.abs(v)>=1000?(v/1000).toLocaleString('id-ID',{maximumFractionDigits:v>=10000?0:1})+' rb':nf(v);
  const es=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const tc=s=>s.toLowerCase().replace(/(^|[\s(-])(\w)/g,(m,p,c)=>p+c.toUpperCase()).replace(/^Ds - /,'DS ').replace(/^Ds /,'DS ').replace(/^Cs /,'CS ').replace(/^Asman /,'Asman ');
  const PAL=['#c8102e','#2f6fdb','#1d9a6c','#e08a00','#7b4fd6','#0f9bb5','#d4508a','#8a8780'];
  const M=X.mon, NI=M.length-1, OK=NI-1; // index Okt

  const st=document.createElement('style');
  st.textContent=`
.xk-card{position:relative;overflow:hidden}
.xk-hd{display:flex;justify-content:space-between;align-items:flex-start;gap:10px;flex-wrap:wrap;margin-bottom:10px}
.xk-hd h3{margin:0}.xk-tag{font-size:11px;padding:3px 8px;border-radius:999px;background:var(--soft);color:var(--mu);white-space:nowrap}
.xk-hm{border-collapse:separate;border-spacing:2px;width:100%;font-size:11.5px}
.xk-hm th{font-weight:500;color:var(--mu);padding:4px 3px;text-align:center;position:static;background:none}
.xk-hm th:first-child,.xk-hm td:first-child{text-align:left;white-space:nowrap;padding-right:8px;font-size:12.5px}
.xk-hm td.c{text-align:center;padding:6px 2px;border-radius:5px;font-variant-numeric:tabular-nums;min-width:38px;border:0}
.xk-hm td.nov{outline:1.5px dashed var(--mu);outline-offset:-2px}
.xk-hm tr:hover td.c{filter:brightness(.93)}
.xk-hm td.sp{padding:0 4px;border:0}
.xk-ins{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:10px;margin:12px 0 4px}
.xk-in{border:1px solid var(--bd);border-radius:12px;padding:10px 12px;background:var(--soft)}
.xk-in b{display:block;font-size:13px;margin-bottom:2px}.xk-in span{font-size:12px;color:var(--mu);line-height:1.4}
.xk-in i{font-style:normal;font-weight:600}
.xk-lg{display:flex;flex-wrap:wrap;gap:6px 12px;font-size:11.5px;color:var(--mu);margin-top:8px}
.xk-lg span{display:inline-flex;align-items:center;gap:5px}.xk-lg i{width:10px;height:10px;border-radius:3px;display:inline-block}
.xk-bar{height:8px;border-radius:4px;background:var(--soft);overflow:hidden;display:flex}
.xk-bar>i{display:block;height:100%}
.xk-vt td,.xk-vt th{font-size:12.5px}
@keyframes xkup{from{transform:scaleY(0)}to{transform:scaleY(1)}}
.xk-anim rect.b{transform-box:fill-box;transform-origin:bottom;animation:xkup .6s cubic-bezier(.2,.8,.2,1) both}
@media (prefers-reduced-motion:reduce){.xk-anim rect.b{animation:none}}
`;
  document.head.appendChild(st);

  // warna heatmap: intensitas relatif terhadap maksimum baris
  const heat=(v,mx)=>{if(!v)return 'background:var(--soft);color:var(--mu)';const t=Math.min(1,v/mx);const a=(.10+t*.80).toFixed(2);return `background:rgba(200,16,46,${a});color:${t>.55?'#fff':'var(--tx)'}`};
  const spark=(a,w=86,h=24)=>{const mx=Math.max(...a,1);const pts=a.map((v,i)=>[(i/(a.length-1))*(w-4)+2,h-2-(v/mx)*(h-6)]);
    const d=pts.map((p,i)=>(i?'L':'M')+p[0].toFixed(1)+' '+p[1].toFixed(1)).join(' ');const l=pts[pts.length-1];
    return `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><path d="${d}" fill="none" stroke="var(--ac)" stroke-width="1.6" stroke-linejoin="round"/><circle cx="${l[0]}" cy="${l[1]}" r="2.4" fill="var(--ac)"/></svg>`};

  function petTrend(){
    const all=Object.entries(X.PM).filter(([n,a])=>a.some(v=>v)&&!/^(BO |HELPER)/.test(n));const big=a=>Math.max(...a.slice(0,NI),a[NI]/X.cut*31)>=1000;const rows=all.filter(([n,a])=>big(a)),hid=all.filter(([n,a])=>!big(a));
    const full=rows.map(([n,a])=>({n,a,m:a.slice(0,OK+1)})).sort((p,q)=>q.a[OK]-p.a[OK]);
    // sorotan
    const base=r=>{const s=r.a.slice(0,7).filter(v=>v);return s.length?s.reduce((x,y)=>x+y,0)/s.length:0};
    const fx=full.filter(r=>!/PLAYER/.test(r.n));const ch=fx.filter(r=>base(r)>3000).map(r=>({r,b:base(r),d:r.a[OK]-base(r),p:r.a[OK]/base(r)-1}));
    const dn=[...ch].sort((p,q)=>p.p-q.p)[0],up=[...ch].sort((p,q)=>q.p-p.p)[0];
    const top=full[0],shr=top.a[OK]/X.TM[OK];
    const nov=X.PM, nRun=r=>r.a[NI]/X.cut*31;
    const sv=fx.filter(r=>r.a[OK]>3000).map(r=>({r,p:nRun(r)/r.a[OK]-1})).sort((p,q)=>p.p-q.p);
    const ins=`<div class="xk-ins">
      <div class="xk-in"><b>📉 Turun paling dalam</b><span><i>${es(tc(dn.r.n))}</i>: rata-rata Jan–Jul ${kf(dn.b)}/bln, Okt tinggal ${kf(dn.r.a[OK])} (${Math.round(dn.p*100)}%).</span></div>
      <div class="xk-in"><b>📈 Naik paling tinggi</b><span><i>${es(tc(up.r.n))}</i>: dari rata-rata ${kf(up.b)}/bln ke ${kf(up.r.a[OK])} di Okt (+${Math.round(up.p*100)}%).</span></div>
      <div class="xk-in"><b>🎯 Ketergantungan</b><span><i>${es(tc(top.n))}</i> menyumbang ${Math.round(shr*100)}% penjualan TAP bulan Okt.</span></div>
      <div class="xk-in"><b>⏱️ Laju Nov (proyeksi 31 hari)</b><span>Paling tertinggal dari Okt: <i>${es(tc(sv[0].r.n))}</i> (${kf(nRun(sv[0].r))} vs ${kf(sv[0].r.a[OK])}, ${Math.round(sv[0].p*100)}%).</span></div>
    </div>`;
    const th='<tr><th>Petugas</th>'+M.map((m,i)=>`<th>${m}${i===NI?'*':''}</th>`).join('')+'<th>Tren</th></tr>';
    const body=full.map(r=>{const mx=Math.max(...r.m,1);
      return `<tr><td>${es(tc(r.n))}</td>${r.a.map((v,i)=>`<td class="c${i===NI?' nov':''}" style="${heat(i===NI?v/X.cut*31:v,mx)}" title="${M[i]}: ${nf(v)}${i===NI?' (1–'+X.cut+' Nov)':''}">${v?kf(v):'–'}</td>`).join('')}<td class="sp">${spark(r.m)}</td></tr>`}).join('');
    // porsi per bulan (stacked 100%)
    const topN=full.slice(0,7).map(r=>r.n);
    const seg=i=>{const tot=X.TM[i]||1;let o=topN.map((n,k)=>`<i style="width:${(X.PM[n][i]/tot*100).toFixed(2)}%;background:${PAL[k]}" title="${es(tc(n))} ${M[i]}: ${Math.round(X.PM[n][i]/tot*100)}%"></i>`).join('');
      const rest=tot-topN.reduce((s,n)=>s+X.PM[n][i],0);return o+`<i style="width:${(rest/tot*100).toFixed(2)}%;background:${PAL[7]}" title="Lainnya ${Math.round(rest/tot*100)}%"></i>`};
    const stack=`<table class="xk-vt" style="width:100%;table-layout:fixed"><tr><th style="text-align:left;width:44px;padding-left:0">Bulan</th><th style="text-align:left">Porsi per petugas</th><th style="width:58px;padding-right:0">Total</th></tr>${M.map((m,i)=>`<tr><td style="text-align:left">${m}${i===NI?'*':''}</td><td><div class="xk-bar">${seg(i)}</div></td><td>${kf(X.TM[i])}</td></tr>`).join('')}</table>
      <div class="xk-lg">${topN.map((n,k)=>`<span><i style="background:${PAL[k]}"></i>${es(tc(n))}</span>`).join('')}<span><i style="background:${PAL[7]}"></i>Lainnya</span></div>`;
    return `<div class="card xk-card" style="margin-top:14px"><div class="xk-hd"><h3>Tren bulanan per petugas · PV 2026</h3><span class="xk-tag">SURYA · cutoff ${X.cut} Nov</span></div>
      <div class="sub">Warna makin merah = makin mendekati bulan terbaik petugas itu. *Nov = 1–${X.cut} Nov; warnanya memakai laju proyeksi 31 hari.</div>${ins}
      <div class="tw" style="margin-top:6px"><table class="xk-hm">${th}${body}</table></div>${hid.length?`<div class="sub">Tidak ditampilkan (penjualan kecil, maks. di bawah 1 rb/bulan): ${hid.map(([n])=>es(tc(n))).join(', ')}.</div>`:''}</div>
      <div class="card" style="margin-top:12px"><h3>Siapa yang menggerakkan TAP tiap bulan</h3>${stack}</div>`;
  }

  function combo(){ // bar inject + garis penjualan
    const W=640,H=200,pl=8,pr=8,pt=14,pb=26,n=M.length,mx=Math.max(...X.TI,...X.TM)*1.08,bw=(W-pl-pr)/n;
    const y=v=>pt+(H-pt-pb)*(1-v/mx);
    let s=`<svg class="xk-anim" viewBox="0 0 ${W} ${H}" width="100%" role="img" aria-label="Inject vs penjualan bulanan">`;
    [0.25,.5,.75,1].forEach(t=>{const yy=y(mx/1.08*t);s+=`<line x1="${pl}" x2="${W-pr}" y1="${yy}" y2="${yy}" stroke="var(--bd)"/>`});
    X.TI.forEach((v,i)=>{const x=pl+i*bw+bw*.18,w=bw*.64;s+=`<rect class="b" style="animation-delay:${i*35}ms" x="${x}" y="${y(v)}" width="${w}" height="${Math.max(0,H-pb-y(v))}" rx="3" fill="${i===NI?'var(--mu)':'var(--bar)'}" opacity="${i===NI?.55:.85}"><title>Inject ${M[i]}: ${nf(v)}</title></rect>`;
      s+=`<text x="${pl+i*bw+bw/2}" y="${H-8}" text-anchor="middle" font-size="11" fill="var(--mu)">${M[i]}${i===NI?'*':''}</text>`});
    const pts=X.TM.map((v,i)=>[pl+i*bw+bw/2,y(v)]);
    s+=`<path d="${pts.map((p,i)=>(i?'L':'M')+p[0]+' '+p[1]).join(' ')}" fill="none" stroke="var(--ac)" stroke-width="2.4" stroke-linejoin="round"/>`;
    pts.forEach((p,i)=>s+=`<circle cx="${p[0]}" cy="${p[1]}" r="3.6" fill="var(--card)" stroke="var(--ac)" stroke-width="2"><title>Penjualan ${M[i]}: ${nf(X.TM[i])}</title></circle>`);
    return s+'</svg>';
  }

  function injCard(){
    const ok=OK,ri=X.TI[ok]/X.TM[ok],rn=X.TI[NI]/X.TM[NI];
    const cum=a=>a.slice(0,OK+1).reduce((x,y)=>x+y,0),gap=cum(X.TI)-cum(X.TM);
    const V=Object.entries(X.INJ).filter(([n,a])=>a.some(v=>v));
    const vt=V.map(([n,a])=>{const mx=Math.max(...a,1);return `<tr><td>${es(n.replace(' HARI',' hari').replace('UNLIMITED','Unl.'))}</td>${a.map((v,i)=>`<td class="c${i===NI?' nov':''}" style="${heat(v,mx)}" title="${M[i]}: ${nf(v)}">${v?kf(v):'–'}</td>`).join('')}</tr>`}).join('');
    // inject vs jual per validity bulan berjalan
    const map={'1D':'1 HARI','2D':'2 HARI','3D':'3 HARI','5D':'5 HARI','7D':'7 HARI','28D':'28 HARI','U24':'UNLIMITED 24 JAM','U48':'UNLIMITED 48 JAM'};
    const rv=Object.keys(map).map(k=>({k,j:X.SV.mtd[k]||0,m1:X.SV.m1[k]||0,i:(X.INJ[map[k]]||[])[NI]||0})).filter(r=>r.j||r.i||r.m1);
    const mxv=Math.max(...rv.map(r=>Math.max(r.j,r.i)),1);
    const vrow=rv.map(r=>{const net=r.i-r.j;const g=r.m1?Math.round((r.j/r.m1-1)*100):null;
      return `<tr><td style="text-align:left">${r.k.replace('U24','Unl. 24 jam').replace('U48','Unl. 48 jam')}</td><td>${nf(r.j)}</td><td class="${g==null?'mu':g<0?'dn':'up'}">${g==null?'–':(g>0?'+':'')+g+'%'}</td><td>${nf(r.i)}</td><td class="${net<0?'dn':'up'}">${net>0?'+':net<0?'−':''}${nf(Math.abs(net))}</td>
      <td style="width:30%"><div style="display:grid;gap:3px"><div class="xk-bar"><i style="width:${r.j/mxv*100}%;background:var(--ac)"></i></div><div class="xk-bar"><i style="width:${r.i/mxv*100}%;background:var(--bar)"></i></div></div></td></tr>`}).join('');
    const drain=rv.filter(r=>r.j>500&&r.i<r.j*.2).map(r=>r.k);
    return `<div class="card xk-card" style="margin-top:14px"><div class="xk-hd"><h3>Inject vs penjualan PV · 2026</h3><span class="xk-tag">SURYA · cutoff ${X.cut} Nov</span></div>
      <div class="kpi"><div class="k"><div class="t">Inject 1–${X.cut} Nov</div><div class="v">${nf(X.TI[NI])}</div><div class="s">${rn.toFixed(2).replace('.',',')}× penjualan (${nf(X.TM[NI])})</div></div>
      <div class="k"><div class="t">Inject Okt</div><div class="v">${nf(X.TI[ok])}</div><div class="s">${ri.toFixed(2).replace('.',',')}× penjualan Okt (${nf(X.TM[ok])})</div></div>
      <div class="k"><div class="t">Selisih kumulatif Jan–Okt</div><div class="v ${gap>0?'':'dn'}">${gap>0?'+':'−'}${nf(Math.abs(gap))}</div><div class="s">inject − penjualan</div></div></div>
      ${combo()}<div class="xk-lg"><span><i style="background:var(--bar)"></i>Inject</span><span><i style="background:var(--ac);border-radius:50%"></i>Penjualan</span><span>*Nov = 1–${X.cut} Nov</span></div>
      <div class="sub" style="margin-top:6px">${(()=>{const o=M.slice(0,NI).filter((m,i)=>X.TM[i]>X.TI[i]);return o.length?`Bulan penjualan melebihi inject (stok terkuras): <b>${o.join(', ')}</b>. `:'Inject selalu di atas penjualan sepanjang tahun. '})()}${X.TM[ok]>X.TI[ok]?`Okt: jual ${kf(X.TM[ok])} vs inject ${kf(X.TI[ok])}. `:''}Nov 1–${X.cut}: inject ${rn.toFixed(1).replace('.',',')}× penjualan.</div></div>
      <div class="card tw" style="margin-top:12px"><h3>Inject vs jual per validity · 1–${X.cut} Nov</h3>
      <table class="xk-vt"><tr><th style="text-align:left">Validity</th><th>Jual</th><th>vs 1–${X.cut} Okt</th><th>Inject</th><th>Net stok</th><th></th></tr>${vrow}</table>
      <div class="xk-lg"><span><i style="background:var(--ac)"></i>Jual</span><span><i style="background:var(--bar)"></i>Inject</span></div>
      ${drain.length?`<div class="note" style="margin-top:10px">⚠️ <b>${drain.join(', ')}</b> laku tapi hampir tidak di-inject bulan ini, jadi stoknya terus terkuras. Cek ketersediaan sebelum outlet kehabisan.</div>`:''}</div>
      ${X.SVM?(()=>{const W=Object.entries(X.SVM).filter(([n,a])=>a.some(v=>v));const t=W.map(([n,a])=>{const mx=Math.max(...a,1);return `<tr><td>${es(n.replace(' HARI',' hari').replace('UNLIMITED','Unl.'))}</td>${a.map((v,i)=>`<td class="c${i===NI?' nov':''}" style="${heat(v,mx)}" title="${M[i]}: ${nf(v)}">${v?kf(v):'–'}</td>`).join('')}</tr>`}).join('');return `<div class="card tw" style="margin-top:12px"><h3>Penjualan bulanan per validity</h3><table class="xk-hm"><tr><th>Validity</th>${M.map((m,i)=>`<th>${m}${i===NI?'*':''}</th>`).join('')}</tr>${t}</table><div class="sub" style="margin-top:6px">*Nov = 1–${X.cut} Nov · sumber SURYA (Penjualan Bulanan per Validity Group)</div></div>`})():''}
      <div class="card tw" style="margin-top:12px"><h3>Inject bulanan per validity</h3><table class="xk-hm"><tr><th>Validity</th>${M.map((m,i)=>`<th>${m}${i===NI?'*':''}</th>`).join('')}</tr>${vt}</table>
      <div class="sub">Warna relatif terhadap bulan tertinggi tiap validity.</div></div>`;
  }


  // ===== Stock on Hand: minimal 15 hari kerja (Senin–Sabtu) =====
  const MINHK=15;
  const hk=(d,m=10,y=2026)=>{let n=0;for(let i=1;i<=d;i++){if(new Date(y,m,i).getDay()!==0)n++}return n};
  let sohP='PV';
  function sohCard(){
    const P=(D.P||{})[sohP]||{};const ds=Object.keys(P).map(Number).sort((a,b)=>a-b);const d=ds[ds.length-1];
    if(!d)return `<div class="note">Laporan petugas ${sohP} belum ada.</div>`;
    const R=P[d],H=hk(d);
    const rows=R.rows.filter(r=>!/^(BO |DS BAGAN|HELPER)/.test(r.nm)&&(r.mtd||r.stok)).map(r=>{
      const rate=r.mtd/H,need=Math.ceil(rate*MINHK),dk=rate>0?r.stok/rate:(r.stok>0?Infinity:0),gap=r.stok-need;
      const stt=rate===0?(r.stok?'idle':'none'):dk>=MINHK?'ok':dk>=7?'warn':'crit';return{...r,rate,need,dk,gap,stt}})
      .sort((a,b)=>({crit:0,warn:1,ok:2,idle:3,none:4}[a.stt]-{crit:0,warn:1,ok:2,idle:3,none:4}[b.stt])||(a.gap-b.gap));
    const act=rows.filter(r=>r.rate>0),kurang=act.filter(r=>r.gap<0),tk=kurang.reduce((s,r)=>s-r.gap,0);
    const sfStok=R.rows.filter(r=>!/^BO /.test(r.nm)).reduce((t,r)=>t+r.stok,0),bo=Math.max(0,R.tap.stok-sfStok);
    const tRate=R.tap.mtd/H,tNeed=Math.ceil(tRate*MINHK),tDk=tRate?R.tap.stok/tRate:0;
    const lab={ok:['Aman','k4'],warn:['Waspada','k2'],crit:['Kritis','k1'],idle:['Tidak jual','k0'],none:['–','k0']};
    const unit=sohP==='SA'?'pcs':'pcs';
    const tr=rows.map(r=>{const w=Math.min(100,r.dk===Infinity?100:r.dk/MINHK*100);
      return `<tr><td style="text-align:left"><span class="xs-f">${es(tc(r.nm))}</span><span class="xs-s">${es(tc(r.nm).replace(/^DS /,"").replace(/ Bagan Batu$/,"").split(" ").slice(0,2).join(" "))}</span></td><td class="xs-h">${nf(r.rate)}</td><td>${nf(r.stok)}</td><td class="xs-h">${nf(r.need)}</td>
      <td><div class="xs-d"><b>${r.dk===Infinity?'∞':r.rate?(r.dk<10?r.dk.toFixed(1).replace('.',','):Math.round(r.dk)):'–'}</b><span class="xs-bar"><i class="${lab[r.stt][1]}" style="width:${w}%"></i><em style="left:100%"></em></span></div></td>
      <td class="${r.gap<0?'dn':''}">${r.rate?(r.gap<0?'+'+nf(-r.gap):'–'):'–'}</td><td><span class="xs-st ${lab[r.stt][1]}">${lab[r.stt][0]}</span></td></tr>`}).join('');
    const crit=act.filter(r=>r.stt==='crit');
    return `<div class="card xk-card" id="xsoh" style="margin-top:14px"><div class="xk-hd"><h3>Stock on Hand · minimal ${MINHK} hari kerja</h3>
      <div class="seg xs-seg">${['PV','SA'].map(p=>`<button data-sp="${p}" class="${p===sohP?'on':''}">${p}</button>`).join('')}</div></div>
      <div class="sub">Laporan petugas ${sohP} cutoff <b>${d} Nov</b> · ${H} hari kerja berjalan (Senin–Sabtu). Laju/hari kerja = MTD ÷ ${H}. Kebutuhan = laju × ${MINHK} hari kerja.</div>
      <div class="kpi"><div class="k"><div class="t">SF di bawah ${MINHK} HK</div><div class="v ${kurang.length?'dn':''}">${kurang.length}<small style="font-size:.5em;color:var(--mu)"> / ${act.length}</small></div><div class="s">${crit.length} kritis (&lt;7 hari kerja)</div></div>
      <div class="k"><div class="t">Total harus ditambah</div><div class="v">${nf(tk)}</div><div class="s">${unit} supaya semua SF ≥ ${MINHK} HK</div></div>
      <div class="k"><div class="t">Stok gudang siap distribusi</div><div class="v ${bo<tk?'dn':''}">${nf(bo)}</div><div class="s">${bo>=tk?`cukup menutup kekurangan SF (sisa ${nf(bo-tk)})`:`kurang ${nf(tk-bo)} untuk menutup SF`} · stok TAP − stok SF</div></div>
      <div class="k"><div class="t">TAP total</div><div class="v">${Math.round(tDk)} HK</div><div class="s">stok ${nf(R.tap.stok)} · butuh ${nf(tNeed)}</div></div></div>
      <div class="tw"><table class="xk-vt xs-t"><tr><th style="text-align:left">Petugas</th><th class="xs-h">Laju/HK</th><th>Stok SF</th><th class="xs-h">Butuh ${MINHK} HK</th><th>HK</th><th>Tambah</th><th>Status</th></tr>${tr}</table></div>
      <div class="kpl"><span><i style="background:#0f8a52"></i>Aman ≥${MINHK} HK</span><span><i style="background:#e08a00"></i>Waspada 7–${MINHK-1} HK</span><span><i style="background:#c8102e"></i>Kritis &lt;7 HK</span><span>Garis tipis = batas ${MINHK} HK</span></div>
      ${crit.length?`<div class="note" style="margin-top:10px">⚠️ Prioritas isi stok: ${crit.slice(0,5).map(r=>`<b>${es(tc(r.nm))}</b> (+${nf(-r.gap)})`).join(', ')}.</div>`:''}</div>`;
  }
  const st2=document.createElement('style');st2.textContent=`
.xs-seg button{padding:5px 12px}.xs-mx td.mx{text-align:center;border-radius:6px;padding:5px 3px;line-height:1.15;min-width:58px}.xs-mx td.mx b{display:block;font-size:13px}.xs-mx td.mx small{display:block;font-size:10.5px;opacity:.9;white-space:nowrap}.xs-mx td.mx.k4{background:rgba(15,138,82,.12)}.xs-mx td.mx.k2{background:rgba(224,138,0,.16)}.xs-mx td.mx.k1{background:rgba(200,16,46,.14)}.xs-mx td.mx.k1 small{color:#c8102e;font-weight:600}.xs-mx td.mx.k0{color:var(--mu)}.xs-mx{border-collapse:separate;border-spacing:2px}.xs-s{display:none}.xs-t td,.xs-t th{white-space:nowrap}
.xs-d{display:flex;align-items:center;gap:8px;justify-content:flex-end}.xs-d b{min-width:28px;text-align:right;font-weight:600}
.xs-bar{position:relative;width:70px;height:6px;border-radius:3px;background:var(--soft);display:inline-block}
.xs-bar i{position:absolute;left:0;top:0;bottom:0;border-radius:3px}.xs-bar em{position:absolute;top:-3px;bottom:-3px;width:2px;margin-left:-2px;background:var(--tx);opacity:.45}
.xs-bar i.k4{background:#0f8a52}.xs-bar i.k2{background:#e08a00}.xs-bar i.k1{background:#c8102e}.xs-bar i.k0{background:var(--mu)}
.xs-st{display:inline-block;min-width:66px;text-align:center;font-size:11.5px;font-weight:600;padding:3px 8px;border-radius:999px}
.xs-st.k4{color:#0f8a52;background:rgba(15,138,82,.13)}.xs-st.k2{color:#b86a00;background:rgba(224,138,0,.15)}.xs-st.k1{color:#c8102e;background:rgba(200,16,46,.12)}.xs-st.k0{color:var(--mu);background:var(--soft)}
.kpl{display:flex;flex-wrap:wrap;gap:10px;font-size:11.5px;color:var(--mu);margin-top:8px}.kpl span{display:inline-flex;align-items:center;gap:5px}.kpl i{width:9px;height:9px;border-radius:3px;display:inline-block}
@media (max-width:560px){:is(#xsoh,#xsohv,#xsohm) .xs-d{display:block;text-align:right}:is(#xsoh,#xsohv,#xsohm) .xs-d b{min-width:0}:is(#xsoh,#xsohv,#xsohm) .xs-t td:nth-child(5),:is(#xsoh,#xsohv,#xsohm) .xs-t th:nth-child(5){width:1%}:is(#xsoh,#xsohv,#xsohm) .xs-f{display:none}:is(#xsoh,#xsohv,#xsohm) .xs-s{display:inline}:is(#xsoh,#xsohv,#xsohm) .xs-t .xs-h{display:none}:is(#xsoh,#xsohv,#xsohm) .xs-bar{display:none}:is(#xsoh,#xsohv,#xsohm) .xs-t td,:is(#xsoh,#xsohv,#xsohm) .xs-t th{padding-left:4px;padding-right:4px;font-size:12px}:is(#xsoh,#xsohv,#xsohm) .xs-t td:first-child{white-space:normal;min-width:0}:is(#xsoh,#xsohv,#xsohm) .xs-st{min-width:0;padding:2px 6px;font-size:11px}}@media (prefers-color-scheme:dark){.xs-st.k4{color:#4cd38f}.xs-st.k2{color:#ffb547}.xs-st.k1{color:#ff6b7d}}`;
  document.head.appendChild(st2);

  function sohVal(){
    const SK=(D.STK||[]);if(!SK.length||!X.SV)return '';const L=SK[SK.length-1],H=hk(X.SV.d);
    const vk=(g,n)=>n==='Segel'?'SEG':/^UNLIMITED 24/.test(n)?'U24':/^UNLIMITED 48/.test(n)?'U48':(m=>m?m[1]+'D':null)(n.match(/^(\d+) hari/));
    const st={};L.items.filter(x=>x[0]!=='SA').forEach(([g,n,q])=>{const k=vk(g,n);if(!k)return;st[k]=st[k]||{r:0,b:0};st[k][g==='Reguler'?'r':'b']+=q});
    const ord=['1D','2D','3D','5D','7D','14D','28D','U24','U48'],nm=k=>k==='U24'?'Unl. 24 jam':k==='U48'?'Unl. 48 jam':k.replace('D',' hari');
    const lab={ok:['Aman','k4'],warn:['Waspada','k2'],crit:['Kritis','k1'],idle:['Tidak laku','k0']};
    const rows=ord.filter(k=>st[k]||X.SV.mtd[k]).map(k=>{const j=X.SV.mtd[k]||0,q=(st[k]||{r:0,b:0}),stok=q.r+q.b,rate=j/H,need=Math.ceil(rate*MINHK),dk=rate?stok/rate:Infinity,gap=stok-need;
      return{k,j,q,stok,rate,need,dk,gap,stt:!rate?'idle':dk>=MINHK?'ok':dk>=7?'warn':'crit'}});
    const seg=st.SEG||{r:0,b:0},segT=seg.r+seg.b,kur=rows.filter(r=>r.gap<0),tk=kur.reduce((t,r)=>t-r.gap,0);
    const tr=rows.map(r=>`<tr><td style="text-align:left"><b>${nm(r.k)}</b><div class="mu" style="font-size:11px">Reg ${nf(r.q.r)} · byU ${nf(r.q.b)}</div></td><td class="xs-h">${nf(r.j)}</td><td class="xs-h">${nf(r.rate)}</td><td>${nf(r.stok)}</td>
      <td><b>${r.dk===Infinity?'∞':r.dk<10?r.dk.toFixed(1).replace('.',','):Math.round(r.dk)}</b></td><td class="${r.gap<0?'dn':''}">${r.gap<0?'+'+nf(-r.gap):'–'}</td><td><span class="xs-st ${lab[r.stt][1]}">${lab[r.stt][0]}</span></td></tr>`).join('');
    const crit=rows.filter(r=>r.stt==='crit');
    return `<div class="card" id="xsohv" style="margin-top:12px"><h3>Stock on Hand per validity · VF</h3>
      <div class="sub">Stok gudang + SF (file Stock Gudang ${L.d} Nov) dibanding laju jual per validity 1–${X.SV.d} Nov (${H} hari kerja). Kebutuhan = laju/HK × ${MINHK}.</div>
      <div class="tw"><table class="xk-vt xs-t"><tr><th style="text-align:left">Validity</th><th class="xs-h">Jual 1–${X.SV.d}</th><th class="xs-h">Laju/HK</th><th>Stok</th><th>HK</th><th>Tambah</th><th>Status</th></tr>${tr}
      <tr><td style="text-align:left"><b>Segel</b><div class="mu" style="font-size:11px">Reg ${nf(seg.r)} · byU ${nf(seg.b)}</div></td><td class="xs-h">–</td><td class="xs-h">–</td><td>${nf(segT)}</td><td>–</td><td>–</td><td><span class="xs-st k0">Cadangan</span></td></tr></table></div>
      <div class="${kur.length?'note':'sub'}" style="margin-top:10px">${kur.length?`Kurang dari ${MINHK} HK: ${kur.map(r=>`<b>${nm(r.k)}</b> (+${nf(-r.gap)})`).join(', ')}. Total ${nf(tk)} pcs. Stok segel ${nf(segT)} ${segT>=tk?'<b>cukup</b> untuk di-inject menutup semuanya':`<b>kurang ${nf(tk-segT)}</b>, perlu tambah order`}.`:`✅ Di level TAP (gudang + SF) semua validity sudah ≥ ${MINHK} hari kerja. Yang kurang ada di tangan SF, lihat tabel per petugas di atas.`}${crit.length?` Prioritas inject: <b>${crit.map(r=>nm(r.k)).join(', ')}</b>.`:''}</div></div>`;
  }

  let mxB='tg';
  function sohMx(){
    const isSA=sohP==='SA',V=isSA?X.SOHS:X.SOHV;if(!V)return '';const H=hk(V.ad||V.d),VL=isSA?['3GB','5GB','7GB','10GB']:[1,2,3,5,7,28],vn=v=>isSA?v:v+' hari',vs=v=>isSA?v:v+'H';
    const by={};V.rows.forEach(([sf,v,tg,td,act,oh,rek,stt])=>{(by[sf]=by[sf]||{})[v]={tg,td,act,oh,rek,stt}});
    const cell=c=>{const base=mxB==='tg'&&c.td>0?c.td:c.act/H,need=Math.ceil(base*MINHK),dk=base>0?c.oh/base:(c.oh>0?Infinity:null),add=Math.max(0,need-c.oh);
      const cls=dk===null?'k0':dk>=MINHK?'k4':dk>=7?'k2':'k1';return{...c,base,need,dk,add,cls,est:mxB==='tg'&&!(c.td>0)}};
    const SF=Object.keys(by).map(sf=>{const cs=VL.map(v=>by[sf][v]?cell(by[sf][v]):null);return{sf,cs,add:cs.reduce((t,c)=>t+(c?c.add:0),0),oh:cs.reduce((t,c)=>t+(c?c.oh:0),0)}}).sort((a,b)=>b.add-a.add);
    const tot=VL.map((v,i)=>SF.reduce((t,r)=>t+(r.cs[i]?r.cs[i].add:0),0)),TT=tot.reduce((a,b)=>a+b,0);
    const fmtd=d=>d===null?'–':d===Infinity?'∞':d<10?d.toFixed(1).replace('.',','):Math.round(d);
    const tr=SF.map(r=>`<tr><td style="text-align:left"><span class="xs-f">${es(tc(r.sf))}</span><span class="xs-s">${es(tc(r.sf).split(' ').slice(0,2).join(' '))}</span></td>${r.cs.map((c,i)=>c?`<td class="mx ${c.cls}" title="${vn(VL[i])} · OH ${nf(c.oh)} · target daily ${nf(c.td)} · jual MTD ${nf(c.act)}${c.est?' · target belum diatur, pakai laju jual':''}"><b>${nf(c.oh)}</b><small>${c.dk===null?'tidak laku':fmtd(c.dk)+' HK'}${c.add?` · +${nf(c.add)}`:''}</small></td>`:'<td class="mx k0">–</td>').join('')}<td class="${r.add?'dn':''}"><b>${r.add?'+'+nf(r.add):'–'}</b></td></tr>`).join('');
    const top=SF.filter(r=>r.add).slice(0,3).map(r=>{const w=r.cs.map((c,i)=>c&&c.add?`${vs(VL[i])} ${nf(c.add)}`:'').filter(Boolean).join(', ');return `<b>${es(tc(r.sf))}</b> (${w})`});
    const srt=V.rows.filter(r=>r[7]==='KURANG').length;
    return `<div class="card" id="xsohm" style="margin-top:12px"><div class="xk-hd"><h3>Stock on Hand per SF × ${isSA?'paket · SA':'validity · PV Reguler'}</h3>${isSA?'<span class="xk-tag">target SA belum diatur di SURYA · pakai laju jual</span>':`<div class="seg xs-seg"><button data-mb="tg" class="${mxB==='tg'?'on':''}">Target SURYA</button><button data-mb="act" class="${mxB==='act'?'on':''}">Laju jual</button></div>`}</div>
      <div class="sub">Angka besar = stok di tangan SF (OH). Bawahnya = bertahan berapa hari kerja dan tambahan supaya cukup ${MINHK} HK. Kebutuhan per hari = ${mxB==='tg'?`<b>target daily SURYA</b> (sisa target ÷ ${V.sisa} hari kerja tersisa; kalau target belum diatur, pakai laju jual)`:`<b>laju jual aktual</b> 1–${V.ad||V.d} Nov ÷ ${H} hari kerja`}. Sumber: SURYA Stock on Hand ${V.d} Nov.</div>
      <div class="kpi"><div class="k"><div class="t">Total kirim ke SF</div><div class="v">${nf(TT)}</div><div class="s">pcs supaya semua sel ≥ ${MINHK} HK</div></div>
      <div class="k"><div class="t">Paling banyak dibutuhkan</div><div class="v">${(i=>vn(VL[i]))(tot.indexOf(Math.max(...tot)))}</div><div class="s">${nf(Math.max(...tot))} pcs</div></div>
      <div class="k"><div class="t">Status SURYA "Kurang"</div><div class="v ${srt?'dn':''}">${srt}</div><div class="s">dari ${V.rows.length} sel (stok &lt; target 1 hari)</div></div></div>
      <div class="tw"><table class="xk-vt xs-mx"><tr><th style="text-align:left">SF</th>${VL.map(v=>`<th>${vn(v)}</th>`).join('')}<th>Tambah</th></tr>${tr}
      <tr class="tot"><td style="text-align:left"><b>Total</b></td>${tot.map(t=>`<td><b>${t?'+'+nf(t):'–'}</b></td>`).join('')}<td class="dn"><b>+${nf(TT)}</b></td></tr></table></div>
      <div class="kpl"><span><i style="background:#0f8a52"></i>≥${MINHK} HK</span><span><i style="background:#e08a00"></i>7–${MINHK-1} HK</span><span><i style="background:#c8102e"></i>&lt;7 HK</span><span><i style="background:var(--mu)"></i>tidak ada kebutuhan</span></div>
      ${top.length?`<div class="note" style="margin-top:10px">🚚 Kirim dulu: ${top.join('; ')}.</div>`:''}</div>`;
  }
  function sgfCard(){
    const G=X.SGF;if(!G)return '';
    const grp=c=>c.startsWith('REGULER SEGEL')?'pvs':c.startsWith('REGULER')?'pv':c.startsWith('BYU SEGEL')?'bys':c.startsWith('BYU')?'by':c.startsWith('SA SEGEL')?'sas':c.startsWith('SA SA SA BYU')?'sab':c.startsWith('SA SA SA')?'sa':'x';
    const lb=c=>c.replace(/^REGULER (\d+ HARI) /,'').replace(/^BYU (\d+ HARI|UNLIMITED \d+ JAM) (BYU )?/,'ByU ').replace(/^SA SA SA /,'').replace(/^SA SEGEL /,'').replace('(revamp)','').replace('(new varian)','').trim();
    const kur={},sv={};(X.SOHV&&X.SOHV.rows||[]).forEach(r=>{kur[r[0]]=(kur[r[0]]||0)+r[6]});
    const rows=G.rows.map(([sf,v])=>{const t={pv:0,pvs:0,by:0,bys:0,sa:0,sab:0,sas:0},det={};v.forEach((q,i)=>{if(!q)return;const g=grp(G.c[i]);t[g]=(t[g]||0)+q;(det[g]=det[g]||[]).push(lb(G.c[i])+' '+nf(q))});return{sf,t,det,tot:v.reduce((a,b)=>a+b,0)}}).filter(r=>r.tot);
    const bo=rows.find(r=>/^BO /.test(r.sf)),L=rows.filter(r=>r!==bo).sort((a,b)=>b.t.pv-a.t.pv);
    const td=(r,g,cls)=>`<td class="${cls||''}" title="${es((r.det[g]||[]).join(' · '))}">${r.t[g]?nf(r.t[g]):'<span class="mu">–</span>'}</td>`;
    const T=k=>L.reduce((a,r)=>a+r.t[k],0);
    const tr=L.map(r=>{const k=kur[r.sf];return `<tr><td style="text-align:left"><span class="xs-f">${es(tc(r.sf))}</span><span class="xs-s">${es(tc(r.sf).split(' ').slice(0,2).join(' '))}</span></td>${td(r,'pv')}<td class="${k?'dn':'mu'}">${k?'+'+nf(k):'–'}</td>${td(r,'by')}${td(r,'sa')}${td(r,'sab')}<td><b>${nf(r.tot)}</b></td></tr>`}).join('');
    return `<div class="card" id="xsgf" style="margin-top:12px"><div class="xk-hd"><h3>Stok lengkap per SF · PV, ByU, SA</h3><span class="xk-tag">SURYA Stock Gudang SF · ${G.d} Nov</span></div>
      <div class="sub">Melengkapi Stock on Hand: stok ByU dan SA per denom, plus ASMAN/DS. Kolom <b>Kurang PV</b> = rekomendasi tambahan dari Stock on Hand ${X.SOHV?X.SOHV.d+' Nov':''}. Ketuk angka untuk rincian produk.</div>
      ${bo?`<div class="kpi"><div class="k"><div class="t">Gudang · PV segel</div><div class="v">${nf(bo.t.pvs)}</div><div class="s">BO Bagan Batu</div></div><div class="k"><div class="t">Gudang · ByU segel</div><div class="v">${nf(bo.t.bys)}</div><div class="s">BO Bagan Batu</div></div><div class="k"><div class="t">PV inject di SF</div><div class="v">${nf(T('pv'))}</div><div class="s">ByU ${nf(T('by'))} · SA ${nf(T('sa')+T('sab'))}</div></div></div>`:''}
      <div class="tw"><table class="xk-vt xs-mx"><tr><th style="text-align:left">SF</th><th>PV Reg</th><th>Kurang PV</th><th>ByU</th><th>SA</th><th>SA ByU</th><th>Total</th></tr>${tr}
      <tr class="tot"><td style="text-align:left"><b>Total SF</b></td><td><b>${nf(T('pv'))}</b></td><td class="dn"><b>+${nf(Object.values(kur).reduce((a,b)=>a+b,0))}</b></td><td><b>${nf(T('by'))}</b></td><td><b>${nf(T('sa'))}</b></td><td><b>${nf(T('sab'))}</b></td><td><b>${nf(L.reduce((a,r)=>a+r.tot,0))}</b></td></tr></table></div>
      <div id="xsgfd" class="sub" style="margin-top:8px"></div></div>`;
  }
  document.addEventListener('click',e=>{const c=e.target.closest('#xsgf td[title]');if(!c)return;const d=document.getElementById('xsgfd');if(d)d.textContent=c.title||'–'});
  function putSoh(){const ps=document.getElementById('p-stok');if(!ps)return;const old=document.getElementById('xsoh');const h=sohCard();
    if(old)old.outerHTML=h;else ps.insertAdjacentHTML('afterbegin',h);const ov=document.getElementById('xsohv');if(ov)ov.remove();const om=document.getElementById('xsohm');if(om)om.remove();const og=document.getElementById('xsgf');if(og)og.remove();document.getElementById('xsoh').insertAdjacentHTML('afterend',sohMx()+((sohP==='PV'?sohVal():'')+sgfCard()))}
  document.addEventListener('click',e=>{const b=e.target.closest('#xsoh [data-sp]');if(b){sohP=b.dataset.sp;putSoh()}const m=e.target.closest('#xsohm [data-mb]');if(m){mxB=m.dataset.mb;const o=document.getElementById('xsohm');if(o)o.outerHTML=sohMx()}});
  const oPet=window.rPet,oStok=window.rStok;
  const bbBar=()=>{const c=(typeof BB!=='undefined')&&BB[S.prod];return c?`<div class="note" style="margin-bottom:10px">📌 <b>Catatan khusus:</b> ${c.ket}</div>`:''};
  if(typeof oPet==='function')window.rPet=function(){oPet.apply(this,arguments);try{const pp=document.getElementById('p-pet');pp.insertAdjacentHTML('afterbegin',bbBar());if(S.prod==='PV')pp.insertAdjacentHTML('beforeend',petTrend())}catch(e){console.error(e)}};
  if(typeof oStok==='function')window.rStok=function(){oStok.apply(this,arguments);try{document.getElementById('p-stok').insertAdjacentHTML('beforeend',injCard());putSoh()}catch(e){console.error(e)}};
  try{rPet()}catch(e){}
  try{const ps=document.getElementById('p-stok');if(ps&&ps.innerHTML&&!ps.querySelector('.xk-card')){ps.insertAdjacentHTML('beforeend',injCard());putSoh()}}catch(e){console.error(e)}
})();
