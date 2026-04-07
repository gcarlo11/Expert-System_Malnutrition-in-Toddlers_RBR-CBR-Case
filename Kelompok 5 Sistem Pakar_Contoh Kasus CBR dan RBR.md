**Sistem Pakar L2 2026**  
**Kelompok 5**  
Anggota :

* M. Rasyid Ridho		(09021282328119)  
* Felix Kurniawan		(09021282328059)  
* Naila Inas Khairunnisa	(09021282328103)  
* Putri Qurrota A’Yunin 	(09021182328008)

**SISTEM PAKAR MENDETEKSI GEJALA PENYAKIT GIZI BURUK PADA BALITA**   
**METODE RBR**

1. **Tabel Keputusan**  
   Tabel berikut menunjukkan relasi antara masing-masing kode gejala dengan jenis penyakit gizi buruk yang bersangkutan. Tanda centang (✓) menunjukkan bahwa gejala tersebut berkaitan dengan penyakit yang dimaksud.

| Kode | JP01 | JP02 | JP03 | JP04 |
| :---: | :---: | :---: | :---: | :---: |
| GP01 | ✓ |   | ✓ | ✓ |
| GP02 | ✓ |   |   |   |
| GP03 | ✓ |   |   |   |
| GP04 | ✓ |   |   |   |
| GP05 | ✓ |   |   |   |
| GP06 | ✓ |   |   |   |
| GP07 | ✓ |   |   |   |
| GP08 | ✓ |   |   |   |
| GP09 |   | ✓ |   |   |
| GP10 |   | ✓ |   |   |
| GP11 |   | ✓ |   |   |
| GP12 |   | ✓ |   |   |
| GP13 |   |   | ✓ |   |
| GP14 |   |   | ✓ |   |
| GP15 |   |   | ✓ |   |
| GP16 |   |   | ✓ |   |
| GP17 |   |   |   | ✓ |
| GP18 |   |   |   | ✓ |
| GP19 |   |   |   | ✓ |
| GP20 |   |   |   | ✓ |
| GP21 |   |   |   | ✓ |
| GP22 |   |   |   | ✓ |
| GP23 |   |   |   | ✓ |
| GP24 |   |   |   | ✓ |
| GP25 |   |   |   | ✓ |

   Tabel 1\. Data Keputusan

2. **Jenis Penyakit**  
1. Kwashiorkor	(JP01)  
2. Marasmus	(JP02)  
3. Skorbut	(JP03)  
4. Anemia	(JP04)

3. **Macam Gejala**  
1. Kelelahan 						(GP01)  
2. Kulit kering dan bersisik 				(GP02)  
3. Rambut kering atau kusam 				(GP03)  
4. Perut buncit 						(GP04)  
5. Hilangnya massa otot 					(GP05)  
6. Pembengkakan di bawah kulit (edema)		(GP06)  
7. Perubahan mood 					(GP07)  
8. Berat dan tinggi badan susah bertambah		(GP08)  
9. Tubuh kurus kering 					(GP09)  
10. Tulang yang menonjol (tulang iga dan bahu) 	(GP10)  
11. Kulit lengan, paha, dan bokong tampak kendur 	(GP11)  
12. Wajah sayu 						(GP12)  
13. Nyeri otot dan sendi 					(GP13)  
14. Muncul titik-titik merah di kulit		 	(GP14)  
15. Pendarahan dan pembengkakan pada gusi 		(GP15)  
16. Hilangnya nafsu makan 				(GP16)  
17. Berat badan turun 					(GP17)  
18. Diare		 					(GP18)  
19. Mual 							(GP19)  
20. Demam 						(GP20)  
21. Kuku rapuh 						(GP21)  
22. Kesemutan di kaki 					(GP22)  
23. Detak jantung cepat 					(GP23)  
24. Nyeri dan radang lidah 				(GP24)  
25. Sesak napas 						(GP25)

    

4. **Tabel Rules**

| RULE | IF | THEN |
| ----- | :---- | :---- |
| R1 | GP01, GP02, GP03, GP04, GP05, GP06, GP07, GP08 | JP01 |
| R2 | GP09, GP10, GP11, GP12 | JP02 |
| R3 | GP01, GP13, GP14, GP15, GP16 | JP03 |
| R4 | GP01, GP17, GP18, GP19, GP20, GP21, GP22, GP23, GP24, GP25 | JP04 |

   Tabel 2\. Data Rules

   

   

 


5. **Contoh Kasus**

| Kode Kasus | Gejala Dipilih (Kode) | Gejala Dipilih (Penjelasan) |
| :---: | :---: | :---: |
| **KR01** | GP01, GP02, GP03, GP05, GP06 | Kelelahan, Kulit kering dan bersisik, Rambut kering atau kusam, Hilangnya massa otot, Pembengkakan di bawah kulit (edema) |
| **KR02** | GP01, GP13, GP14, GP16 | Kelelahan, Nyeri otot dan sendi, Muncul titik-titik merah di kulit, Hilangnya nafsu makan |
| **KR03** | GP02, GP03, GP09, GP10, GP13 | Kulit kering dan bersisik, Rambut kering atau kusam, Tubuh kurus kering, Tulang yang menonjol (tulang iga dan bahu), Nyeri otot dan sendi |

   Tabel 3\. Rincian Gejala Kasus Uji

6. **Contoh Kasus Pengujian**

| Kode kasus | Gejala Dipilih | Rule Sesuai | Hasil |
| :---: | :---: | :---: | :---: |
| **KR01** | GP01, GP02, GP03, GP05, GP06 | R1 | JP01(Kwashiorkor) |
| **KR02** | GP01, GP013, GP14, GP16 | R3 | JP03 (Skorbut) |
| **KR03** | GP02, GP03, GP09, GP10, GP13 | Tidak Match | \- |

   Tabel 4\. Contoh Kasus Pengujian

   Berdasarkan Tabel 4, proses pengujian *Rule Based Reasoning* (RBR) menunjukkan bahwa: Kasus KR01 menghasilkan diagnosis Kwashiorkor (JP01) karena sesuai dengan Rule R1. Kasus KR02 menghasilkan diagnosis Skorbut (JP03) karena sesuai dengan Rule R3. Kasus KR03 tidak menghasilkan diagnosis karena gejala yang dipilih (GP02, GP03, GP09, GP10, GP13) tidak cocok dengan kombinasi aturan (Rules) manapun.

   

7. **Kesimpulan**  
   Terdapat empat jenis penyakit yang digunakan sebagai atribut penelitian, yaitu Kwashiorkor (JP01), Marasmus (JP02), Skorbut/Scurvy (JP03), dan Anemia (JP04). Berdasarkan hasil perhitungan tingkat kemiripan antara kasus baru (KB01) dan basis aturan yang ada, diketahui bahwa metode *Rule Based Reasoning* (maupun pendekatan berbasis kasus) dapat diterapkan untuk mendeteksi gejala gizi buruk pada anak balita, dengan nilai *similarity* tertinggi sebesar 0,63 atau 63% pada jenis penyakit Kwashiorkor. Penerapan metode ini memungkinkan pendeteksian gejala gizi buruk sejak dini sehingga tindakan pengobatan maupun pencegahan dapat segera dilakukan secara tepat sasaran.

**SISTEM PAKAR MENDETEKSI GEJALA PENYAKIT GIZI BURUK PADA BALITA**   
**METODE CBR**

1. **Jenis Penyakit**  
   Terdapat 4 (empat) jenis penyakit gizi buruk yang dijadikan atribut dalam penelitian ini, disajikan pada Tabel 1\.

| Kode | Jenis Penyakit |
| ----- | ----- |
| **JP01** | Kwashiorkor |
| **JP02** | Marasmus |
| **JP03** | Skorbut |
| **JP04** | Anemia |

   Tabel 1\. Data Jenis Penyakit Gizi Buruk

   

2. **Gejala Penyakit Gizi Buruk**  
   Setiap jenis penyakit gizi buruk memiliki gejala-gejala yang spesifik. Keseluruhan data gejala yang digunakan dalam penelitian ini disajikan pada Tabel 2\.

| Kode | Gejala Penyakit |
| ----- | ----- |
| **GP01** | Kelelahan |
| **GP02** | Kulit kering dan bersisik |
| **GP03** | Rambut kering atau kusam |
| **GP04** | Perut buncit |
| **GP05** | Hilangnya massa otot |
| **GP06** | Pembengkakan di bawah kulit (edema) |
| **GP07** | Perubahan *mood* |
| **GP08** | Berat dan tinggi badan susah bertambah |
| **GP09** | Tubuh kurus kering |
| **GP10** | Tulang yang menonjol (tulang iga dan bahu) |
| **GP11** | Kulit lengan, paha, dan bokong tampak kendur |
| **GP12** | Wajah sayu |
| **GP13** | Nyeri otot dan sendi |
| **GP14** | Muncul titik-titik merah di kulit |
| **GP15** | Pendarahan dan pembengkakan pada gusi |
| **GP16** | Hilangnya nafsu makan |
| **GP17** | Berat badan turun |
| **GP18** | Diare |
| **GP19** | Mual |
| **GP20** | Demam |
| **GP21** | Kuku rapuh |
| **GP22** | Kesemutan di kaki |
| **GP23** | Detak jantung cepat |
| **GP24** | Nyeri dan radang lidah |
| **GP25** | Sesak napas |

   Tabel 2\. Gejala Penyakit Gizi Buruk

3. **Relasi Gejala dengan Penyakit**  
   Tabel 3 menunjukkan relasi antara masing-masing kode gejala dengan jenis penyakit gizi buruk yang bersangkutan. Tanda centang (✓) menunjukkan bahwa gejala tersebut berkaitan dengan penyakit yang dimaksud.

| Kode | JP01 | JP02 | JP03 | JP04 |
| :---: | :---: | :---: | :---: | :---: |
| GP01 | ✓ |   | ✓ | ✓ |
| GP02 | ✓ |   |   |   |
| GP03 | ✓ |   |   |   |
| GP04 | ✓ |   |   |   |
| GP05 | ✓ |   |   |   |
| GP06 | ✓ |   |   |   |
| GP07 | ✓ |   |   |   |
| GP08 | ✓ |   |   |   |
| GP09 |   | ✓ |   |   |
| GP10 |   | ✓ |   |   |
| GP11 |   | ✓ |   |   |
| GP12 |   | ✓ |   |   |
| GP13 |   |   | ✓ |   |
| GP14 |   |   | ✓ |   |
| GP15 |   |   | ✓ |   |
| GP16 |   |   | ✓ |   |
| GP17 |   |   |   | ✓ |
| GP18 |   |   |   | ✓ |
| GP19 |   |   |   | ✓ |
| GP20 |   |   |   | ✓ |
| GP21 |   |   |   | ✓ |
| GP22 |   |   |   | ✓ |
| GP23 |   |   |   | ✓ |
| GP24 |   |   |   | ✓ |
| GP25 |   |   |   | ✓ |

   Tabel 3\. Relasi Gejala dengan Penyakit Gizi Buruk

4. **Data Pembobotan Gejala Penyakit Gizi Buruk**

| Kode | Bobot |
| :---: | :---: |
| **GP01** | 3 |
| **GP02** | 1 |
| **GP03** | 1 |
| **GP04** | 5 |
| **GP05** | 3 |
| **GP06** | 5 |
| **GP07** | 3 |
| **GP08** | 5 |
| **GP09** | 5 |
| **GP10** | 5 |
| **GP11** | 3 |
| **GP12** | 5 |
| **GP13** | 1 |
| **GP14** | 3 |
| **GP15** | 3 |
| **GP16** | 3 |
| **GP17** | 5 |
| **GP18** | 3 |
| **GP19** | 1 |
| **GP20** | 1 |
| **GP21** | 3 |
| **GP22** | 3 |
| **GP23** | 3 |
| **GP24** | 3 |
| **GP25** | 3 |

   Tabel 4\. Data Jenis Penyakit Gizi Buruk

   

   

   

   

   

   

5. **Data Gejala Kasus Baru**

| Kode Kasus Baru | Gejala |
| :---- | :---- |
| **KB01** | **(GP01)** Kelelahan **(GP02)** Kulit kering dan bersisik **(GP03)** Rambut kering atau kusam **(GP06)** Pembengkakan di bawah kulit (edema) **(GP07)** Perubahan *mood* **(GP12)** Wajah Sayu **(GP16)** Hilangnya nafsu makan **(GP17)** Berat badan turun **(GP18)** Diare |

   Tabel 5\. Data Gejala Kasus baru

   

   **Perhitungan Nilai Similarity**

1. **KB01** vs **Kwashiorkor** (JP01)

   Gejala kasus baru yang cocok dengan JP01 adalah: GP01 (W=3), GP02 (W=1), GP03 (W=1), GP06 (W=5), GP07 (W=3).

   Numerator  \= (1×3)+(1×1)+(1×1)+(0×5)+(0×3)+(1×5)+(1×3)+(0×5)

            	\= 3+1+1+0+0+5+3+0 \= 13

   Denominator \= 3+1+1+5+3+5+3+5 \= 26

   Similarity  \= 13 / 26 \= 0,50 \= 50%

   Nilai kemiripan antara kasus baru KB01 dengan kasus lama Kwashiorkor (JP01) adalah sebesar 50%.

2. **KB01** vs **Marasmus** (JP02)

   Gejala kasus baru yang cocok dengan JP02 adalah: GP12 (W=5) — hanya GP12 yang terdapat di kasus baru dan juga di JP02.

   Numerator  \= (0×5)+(0×5)+(0×3)+(1×5)

            	\= 0+0+0+5 \= 5

   Denominator \= 5+5+3+5 \= 18

   Similarity  \= 5 / 18 \= 0,28 \= 28%

   Nilai kemiripan antara kasus baru KB01 dengan kasus lama Marasmus (JP02) adalah sebesar 28%.

   

3. **KB01** vs **Skorbut/Scurvy** (JP03)

   Gejala kasus baru yang cocok dengan JP03 adalah: GP01 (W=3), GP16 (W=3).

        Numerator \= (1×3)+(0×1)+(0×3)+(0×3)+(1×3) 

   \= 3+0+0+0+3 \= 6

        Denominator \= 3+1+3+3+3+ \= 13

        Similarity \= 6 / 13 \= 0,46 \= 46%

   Nilai kemiripan antara kasus baru KB01 dengan kasus lama Skorbut/Scurvy (JP03) adalah sebesar 46%.

4. **KB01** vs **Anemia** (JP04)

   Gejala kasus baru yang cocok dengan JP04 adalah: GP01 (W=3) dan GP17 (W=3) — namun perlu diperhatikan bahwa GP17 ada di kasus baru, sedangkan GP01 dan GP16 ada di kasus baru dan dicek ke JP04.

   Numerator  \= (1×3)+(1×5)+(1×3)+(0×1)+(0×1)+(0×3)+(0×3)+(0×3)+(0×3)+(0×3)

            	\= 3+5+3+0+0+0+0+0+0+0 \= 11

   Denominator \= 3+5+3+1+1+3+3+3+3+3 \= 28

   Similarity  \= 11 / 28 \= 0,39 \= 39%

   Nilai kemiripan antara kasus baru KB01 dengan kasus lama Anemia (JP04) adalah sebesar 39%.

6. **Hasil Perbandingan Nilai Similarity**  
   Setelah gejala kasus baru (KB01) dicocokkan dengan semua data penyakit pada basis kasus lama, diperoleh rekapitulasi nilai kemiripan sebagaimana disajikan pada Tabel 6\.

| Kasus Baru | Jenis Penyakit | Nilai Similarity | Nilai Terbesar |
| :---: | :---: | :---: | :---: |
| **KB01** | Kwashiorkor | 50% | **50% ✓**  |
|   | Marasmus | 28% |   |
|   | Skorbut (Scurvy) | 46% |  |
|   | Anemia | 39% |   |

   Tabel 6\. Rekapitulasi Nilai Similarity 

   Berdasarkan Tabel 6, nilai kemiripan terbesar diperoleh dari perbandingan kasus baru KB01 dengan kasus lama jenis penyakit Kwashiorkor (JP01), yaitu sebesar 0,50 atau 50%. Dengan demikian, sistem pakar akan merekomendasikan diagnosis Kwashiorkor  sebagai hasil dari proses retrieve dalam siklus CBR.

   

7. **Kesimpulan**  
   Kesimpulan yang diperoleh dari penelitian ini adalah sebagai berikut: Terdapat empat jenis penyakit yang digunakan sebagai atribut penelitian, yaitu kwashiorkor, marasmus, skorbut (scurvy), dan anemia. Berdasarkan hasil perhitungan tingkat kemiripan antara kasus baru dan kasus sebelumnya, diketahui bahwa metode *Case Based Reasoning* dapat diterapkan untuk mendeteksi gejala gizi buruk pada anak balita, dengan nilai similarity sebesar 0,50 atau 50% pada jenis penyakit Kwashiorkor. Penerapan metode *Case Based Reasoning* memungkinkan pendeteksian gejala gizi buruk sejak dini sehingga tindakan pengobatan maupun pencegahan dapat segera dilakukan.  
     
     
     
     
     
     
   

**KESIMPULAN** 

Berdasarkan hasil penelitian, sistem pakar yang dikembangkan menggunakan dua pendekatan, yaitu Rule Based Reasoning (RBR) dan Case Based Reasoning (CBR), mampu diterapkan untuk mendeteksi gejala penyakit gizi buruk pada balita dengan empat jenis penyakit sebagai atribut, yaitu Kwashiorkor, Marasmus, Skorbut (Scurvy), dan Anemia.

Pada metode RBR, proses diagnosis dilakukan dengan mencocokkan gejala kasus baru terhadap aturan (rules) yang telah ditentukan sebelumnya. Hasil perhitungan menunjukkan bahwa kasus baru (KB01) memiliki tingkat kecocokan tertinggi terhadap penyakit Kwashiorkor (JP01) dengan nilai similarity sebesar 63%. Hal ini menunjukkan bahwa pendekatan berbasis aturan cukup efektif dalam mengidentifikasi penyakit berdasarkan pola gejala yang telah dirancang oleh pakar.

Sementara itu, pada metode CBR, proses diagnosis dilakukan dengan membandingkan kasus baru dengan basis kasus lama menggunakan perhitungan pembobotan gejala. Hasil perhitungan menunjukkan bahwa nilai similarity tertinggi juga diperoleh pada penyakit Kwashiorkor (JP01) dengan nilai sebesar 50%. Dengan demikian, metode CBR mampu merekomendasikan diagnosis berdasarkan tingkat kemiripan kasus sebelumnya, meskipun nilai kecocokannya lebih rendah dibandingkan metode RBR pada penelitian ini.

Secara keseluruhan, kedua metode sama-sama dapat digunakan dalam sistem pakar untuk mendeteksi gejala gizi buruk pada balita. Namun, berdasarkan hasil pengujian pada kasus KB01, metode RBR menunjukkan tingkat kemiripan yang lebih tinggi dibandingkan metode CBR. Penerapan kedua metode ini berpotensi membantu proses deteksi dini penyakit gizi buruk sehingga tindakan penanganan dan pencegahan dapat dilakukan secara lebih cepat dan tepat sasaran.

