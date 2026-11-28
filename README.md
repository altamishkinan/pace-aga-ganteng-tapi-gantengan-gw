# VeyrionID 1.2.1

Plugin Paper 1.21.1 untuk Kartu Identitas Veyrion, dengan tampilan kartu di layar (HUD) dan item kartu fisik lewat **ItemsAdder**.

## Pasang
1. `mvn package` -> taruh `target/VeyrionID-1.2.1.jar` di `plugins/` (Java 21).
2. Salin folder `itemsadder/contents/veyrion` ke `plugins/ItemsAdder/contents/`.
3. Jalankan `/iazip` (atau restart) supaya resource pack (font kartu + tekstur item) ter-generate.
4. Jalankan `/ki reload`.

## Perintah
| Perintah | Siapa | Fungsi |
|---|---|---|
| `/ki daftar <pemain> <nama> <umur> <DD/MM/YYYY> <ras>` | OP / trusted | Daftarkan pemain & beri kartu fisik (`_` = spasi) |
| `/ki trust <pemain>` | OP | Izinkan pemain mendaftarkan orang lain |
| `/ki untrust <pemain>` | OP | Cabut izin |
| `/ki trustlist` | OP | Daftar pemain trusted |
| `/ki kartu <pemain>` | OP / trusted | Beri ulang kartu fisik |
| `/ki lihat [pemain]` | semua (pemain lain: OP) | Tampilkan kartu di layar |
| `/ki tunjuk` | semua | Tunjukkan kartu ke pemain terdekat |
| `/ki hapus <pemain>` / `/ki reload` | OP | Hapus data / muat ulang config |

Contoh: `/ki daftar Steve Kynaro_Karamazov 17 11/01/2009 Elf`

Interaksi: klik kanan kartu = lihat; klik kanan pemain sambil pegang kartu = tunjukkan. **Sneak** menutup tampilan kartu.

## HUD Kartu Identitas
- Tampilan sesuai `preview_tampilan_hud.png` (tanpa potret): Nama, Umur, Lahir, Ras + petunjuk Sneak.
- **Aset HUD dan kartu fisik terpisah**: HUD di `textures/hud/*` + `font/hud/*`; kartu fisik `textures/item/kartu_identitas.png` tidak diubah dan tidak ditulis generator.
- Isolasi: semua font HUD memakai key `veyrion:hud/*`, tidak ada yang masuk `minecraft:default`, dan lebar total komponen = 0, jadi tidak mengganggu BetterHUD/HUD lain.
- Skala: 1 texel = 0.5 px GUI -> pas 1:1 di **GUI Scale 2 @1080p**. Untuk GUI scale lain geser `hud.offset-x` (default -460).
- Vertikal / ukuran: ubah `ASC_TOP` di `tools/generate_assets.py`, jalankan ulang, lalu `/iazip`:
  `python3 tools/generate_assets.py Kartu_Identitas_Veyrion.png itemsadder/contents`
- Nama dipotong 24 karakter & huruf kapital (font pixel hanya ASCII).
