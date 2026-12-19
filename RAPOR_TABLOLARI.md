# Rapor Tabloları

Grup numarası: 3  
Public GitHub deposu: https://github.com/omercanulus/YazilimTestDogrulama  
Ortam: Son toplu çalıştırma macOS'ta yapıldı (üyeler geliştirme sırasında macOS ve Windows kullandı); Python 3.12.2; Django 5.2.19, pytest 8.4.2, pytest-django 4.14.0, selenium 4.52.0; Google Chrome 158.0.8127.109 (headless)  
Son test komutu: `python -m pytest -v` (ayrı bir terminalde `python manage.py runserver 127.0.0.1:8000` açıkken)

Teslim edilen kod ve testler, GitHub'daki projeyle uyumludur.

## 1. Senaryolar, testler ve son durum

Sonuç sütunu, son kod commit'i [17ec613](https://github.com/omercanulus/YazilimTestDogrulama/commit/17ec613) üzerinde yapılan toplu çalıştırmanın gerçek sonucudur (22 passed).

| Senaryo | Beklenen sonuç | Test adı / araç | Sonuç |
|---|---|---|---|
| S1 | Başlık `Öğrenci Sorgulama`, GET formu ve `Öğrenci numarası giriniz.` mesajı görünür; sonuç kartı yoktur. | `test_s1_page_heading`, `test_s1_initial_page_has_search_form`, `test_s1_initial_page_shows_guidance_without_result` / pytest-django; `test_s1_initial_page_shows_form_and_guidance` / Selenium | Geçti (4/4 PASSED) |
| S2 | `20260001` için Ada Deniz ve numarası sonuç kartında görünür; `Öğrenci bulundu.` mesajı çıkar. | `test_s2_finds_ada_deniz_by_number` / pytest (birim); `test_s2_shows_ada_deniz_card` / pytest-django; `test_s2_user_searches_and_sees_ada_deniz` / Selenium | Geçti (3/3 PASSED) |
| S3 | `20260002` için Ege Kaya görünür; sonuç ilk kayda sabitlenmez. | `test_s3_finds_ege_kaya_not_first_record` / pytest (birim); `test_s3_shows_ege_kaya_card` / pytest-django | Geçti (2/2 PASSED) |
| S4 | `99999999` için `None`; `Öğrenci bulunamadı.` görünür, sonuç kartı DOM'da yoktur. | `test_s4_unknown_number_returns_none` / pytest (birim); `test_s4_unknown_number_shows_not_found_without_card` / pytest-django; `test_s4_unknown_number_shows_not_found` / Selenium | Geçti (3/3 PASSED) |
| S5 | `2026` tam numarayla eşleşmez; `None` döner. | `test_s5_partial_number_does_not_match` / pytest (birim) | Geçti (1/1 PASSED) |
| S6 | Boş sorguda `None`; `Öğrenci numarası giriniz.` görünür, sonuç kartı yoktur. | `test_s6_empty_query_returns_none` / pytest (birim); `test_s6_empty_query_shows_guidance_without_card` / pytest-django | Geçti (2/2 PASSED) |
| S7 | Aynı tarayıcıda `20260001 → 20260002 → 99999999`; sonuç yenilenir, son adımda eski kart kalmaz. | `test_s7_consecutive_searches_update_result` / Selenium | Geçti (1/1 PASSED) |
| S8 | Kaynak liste, kayıtlar ve sıra korunur; tekrar sorgu aynı sonucu verir; döndürülen kaydı değiştirmek kaynağı değiştirmez. | `test_s8_queries_do_not_change_records_or_order`, `test_s8_repeated_query_returns_same_result`, `test_s8_changing_returned_record_does_not_change_source` / pytest (birim) | Geçti (3/3 PASSED) |
| E1 | Dış boşluklar temizlenir: ` 20260001 ` için Ada Deniz bulunur; yalnızca boşluk girilmesi boş sorgu sayılır ve `Öğrenci numarası giriniz.` görünür. | `test_e1_surrounding_spaces_are_ignored`, `test_e1_only_spaces_counts_as_empty_query` / pytest-django; `test_e1_user_types_number_with_spaces` / Selenium | Geçti (3/3 PASSED) |

## 2. İki RED–GREEN döngüsü

| Senaryo | RED commit bağlantısı ve başarısızlık nedeni | GREEN commit bağlantısı ve sonuç |
|---|---|---|
| S1 | [dd6f1f5](https://github.com/omercanulus/YazilimTestDogrulama/commit/dd6f1f5) — Uygulama kodu değiştirilmeden eklenen S1 testleri: sayfada yalnızca `Başlangıç sayfası` başlığı vardı; başlık, form ve yönlendirme mesajı yoktu (4 failed). | [3b8da02](https://github.com/omercanulus/YazilimTestDogrulama/commit/3b8da02) — View ve şablon başlığı, GET formunu ve `Öğrenci numarası giriniz.` mesajını gösterecek şekilde değiştirildi; aynı dört test beklentileri değiştirilmeden geçti (4 passed). |
| S2 | [f68270a](https://github.com/omercanulus/YazilimTestDogrulama/commit/f68270a) — `?student_no=20260001` sorgusunda view sorguyu işlemiyordu; sayfa yine yalnızca başlangıç ekranını gösterdi, `Öğrenci bulundu.` mesajı ve sonuç kartı yoktu (2 failed). | [715257e](https://github.com/omercanulus/YazilimTestDogrulama/commit/715257e) — View sorguyu `find_student` ile işledi, şablona sonuç kartı eklendi; Ada Deniz kartı görünür oldu (7 passed). |

## 3. Üyeler, GitHub hesapları ve katkılar

| Ad soyad | Öğrenci numarası | GitHub kullanıcı adı | Somut katkı | Commit bağlantısı |
|---|---|---|---|---|
| Ömer Can Ulus | 250229106 | omercanulus | Ortak depoyu kurdu ve başlangıç projesini kaydetti; S1 görünüm testlerini (ortak `get_page` yardımcısı dahil) ve S1 Selenium testini yazdı (RED); view ve şablonda başlangıç ekranını uyguladı (GREEN). Üye 5'in S8/E1 commit'lerini inceledi ([inceleme yorumu](https://github.com/omercanulus/YazilimTestDogrulama/commit/17ec6131fd2ff05cfbca12b831d55e3cd46c3e46#commitcomment-216208480)); raporu ve teslim paketini hazırladı. | [f233526](https://github.com/omercanulus/YazilimTestDogrulama/commit/f233526), [dd6f1f5](https://github.com/omercanulus/YazilimTestDogrulama/commit/dd6f1f5), [3b8da02](https://github.com/omercanulus/YazilimTestDogrulama/commit/3b8da02) |
| Sevde Elmas | 230229067 | sevdellmas | S2 birim testini ve `find_student` için ilk en küçük uygulamayı yazdı; S2 görünüm testini, Selenium `search_for` yardımcısını ve tarayıcı akışını yazdı; view'de sorgu işlemeyi ve şablonda sonuç kartını uyguladı. Üye 1'in S1 commit'lerini inceledi ([inceleme yorumu](https://github.com/omercanulus/YazilimTestDogrulama/commit/3b8da0250632af68e5bea58e5360918f0b3a22e2#commitcomment-215104349)). | [02ab0a2](https://github.com/omercanulus/YazilimTestDogrulama/commit/02ab0a2), [d952bd4](https://github.com/omercanulus/YazilimTestDogrulama/commit/d952bd4), [f68270a](https://github.com/omercanulus/YazilimTestDogrulama/commit/f68270a), [715257e](https://github.com/omercanulus/YazilimTestDogrulama/commit/715257e) |
| Berivan Yıldırım | 240229065 | berivanyild | S3 birim ve görünüm testleriyle "hep ilk kaydı döndüren" geçici kodu yakaladı ve tam eşleşmeli aramayı yazdı; S4 için birim, görünüm ve Selenium testlerini yazıp `Öğrenci bulunamadı.` durumunu ekledi. Üye 2'nin S2 commit'lerini inceledi ([inceleme yorumu](https://github.com/omercanulus/YazilimTestDogrulama/commit/715257e7bcdce64c453677f392f466a45209b17e#commitcomment-215203493)). | [df78941](https://github.com/omercanulus/YazilimTestDogrulama/commit/df78941), [3ff3ab1](https://github.com/omercanulus/YazilimTestDogrulama/commit/3ff3ab1), [5315116](https://github.com/omercanulus/YazilimTestDogrulama/commit/5315116), [8305ba9](https://github.com/omercanulus/YazilimTestDogrulama/commit/8305ba9) |
| Elif Şentürk | 240229054 | elifsenturk1 | S5 birim testini yazdı; S6 için birim ve görünüm testlerini yazıp view'i boş dizeyi "sorgu yok" sayacak şekilde düzeltti; S7 ardışık sorgularını tek bir Selenium akışında test etti. Üye 3'ün S3–S4 commit'lerini inceledi ([inceleme yorumu](https://github.com/omercanulus/YazilimTestDogrulama/commit/8305ba99d5f2e9530028a8ea52c4b3334a3026fa#commitcomment-215307362)). | [a7926e6](https://github.com/omercanulus/YazilimTestDogrulama/commit/a7926e6), [8de83ec](https://github.com/omercanulus/YazilimTestDogrulama/commit/8de83ec), [9f7d4be](https://github.com/omercanulus/YazilimTestDogrulama/commit/9f7d4be), [59fa116](https://github.com/omercanulus/YazilimTestDogrulama/commit/59fa116) |
| Ayris Dertsiz | 210229061 | ayrisdertsiz | S8 için kaynak verinin korunmasını sınayan, kopya veriyle çalışan üç birim testi yazdı ve `find_student`'ın kaydın kopyasını döndürmesini sağladı; E1 için iki görünüm ve bir Selenium testi yazıp view'de `.strip()` ile dış boşlukları temizledi. Üye 4'ün S5–S7 commit'lerini inceledi ([inceleme yorumu](https://github.com/omercanulus/YazilimTestDogrulama/commit/59fa1163a6b82ef2eabfb67b94976066347a98dc#commitcomment-216183040)). | [54337f0](https://github.com/omercanulus/YazilimTestDogrulama/commit/54337f0), [ae98ccd](https://github.com/omercanulus/YazilimTestDogrulama/commit/ae98ccd), [ca60ae6](https://github.com/omercanulus/YazilimTestDogrulama/commit/ca60ae6), [17ec613](https://github.com/omercanulus/YazilimTestDogrulama/commit/17ec613) |

Çalışma düzeni: üyeler sırayla çalıştı; her üye kendi senaryolarında hem testi (RED) hem uygulamayı (GREEN) yazdı ve bir sonraki üye bir öncekinin commit'lerini GitHub'da inceledi (Üye 2 → 1, 3 → 2, 4 → 3, 5 → 4, 1 → 5). Üye 5'in dört commit'i GitHub web arayüzünden "Add files via upload" açıklamasıyla yüklendiği için açıklamaları sonradan senaryo kodu ve RED/GREEN aşamasıyla düzeltilmiştir; commit'lerin içeriği, yazarı ve tarihi değişmemiştir.

Tablolar raporda bir uygulama görüntüsü (Şekil 1), bir RED–GREEN karşılaştırması (Şekil 2) ve son toplu test çıktısıyla (Şekil 3) desteklenmiştir.
