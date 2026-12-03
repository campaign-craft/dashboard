/**
 * data/sadams_lark.js — data satu klien: Sarah (Lark / CAF) (@sadams_lark).
 * Bentuknya sama dengan exportAll() tapi hanya berisi 1 klien beserta order & lognya,
 * jadi file ini juga format yang dipakai untuk export/import per klien.
 * Untuk menambah klien baru: salin file ini, ganti isinya, lalu tambahkan <script>-nya di index.html.
 */
(window.LogbookClientData = window.LogbookClientData || []).push({
  "clients": [
    {
      "id": "seed-c2",
      "fiverr_username": "sadams_lark",
      "name": "Sarah (Lark / CAF)",
      "country": "United Kingdom",
      "timezone": "Europe/London",
      "first_contact": "2026-04-15",
      "created_at": "2026-04-15T00:00:00.000Z",
      "notes": "Agensi kreatif (Lark), klien akhir: CAF (Charities Aid Foundation), kampanye \"Better Giving Starts Here\". Platform: The Trade Desk.\nBaru di HTML5, sopan, banyak revisi karena klien akhir sering ganti desain. Desainer in-house mengirim file AI/PDF.\nPelajaran: minta approval statis 100% sebelum animasi; clickTag wajib (sempat terlewat di batch pertama); batasi jumlah ronde revisi di penawaran."
    }
  ],
  "orders": [
    {
      "id": "seed-o8",
      "client_id": "seed-c2",
      "fiverr_order_id": "",
      "gig": "CAF: 20 HTML5 banner + backup GIF (10 ukuran x 2 versi)",
      "order_date": "2026-04-23",
      "value": 280,
      "currency": "USD",
      "status": "completed",
      "revisions": 8,
      "rating": null,
      "scope": "10 ukuran (termasuk 460x1500 left/right skin) x 2 set gambar/copy. Spesifikasi The Trade Desk, clickTAG, file kecil.",
      "delivery_item": "ZIP HTML5 + backup GIF. Revisi: 4 ronde di penawaran, kenyataannya jauh lebih banyak.",
      "preview_link": "https://oakandpine.xyz/preview/caf/20260508/",
      "pricing_note": "Kutipan awal $150 (10 banner), jadi $280 untuk 20. Terlalu murah: banyak revisi desain dari client akhir, lalu extra $150. Naikkan harga atau batasi ronde.",
      "created_at": "2026-04-23T00:00:00.000Z"
    },
    {
      "id": "seed-o9",
      "client_id": "seed-c2",
      "fiverr_order_id": "",
      "gig": "Extra: perubahan kampanye / layout CAF",
      "order_date": "2026-05-08",
      "value": 150,
      "currency": "USD",
      "status": "delivered",
      "revisions": 0,
      "rating": null,
      "scope": "Tambahan karena perubahan layout berulang dan sapuan warna tombol \"Find out more\" hijau.",
      "delivery_item": "",
      "preview_link": "",
      "pricing_note": "Usul awal $100, naik jadi $150; Sarah setuju tanpa nego dan menagihkannya ke client.",
      "created_at": "2026-05-08T00:00:00.000Z"
    },
    {
      "id": "seed-o10",
      "client_id": "seed-c2",
      "fiverr_order_id": "",
      "gig": "CAF BGSH2: 18 HTML5 banner (2 konsep x 9 ukuran)",
      "order_date": "2026-10-09",
      "value": 350,
      "currency": "USD",
      "status": "in_progress",
      "revisions": 2,
      "rating": null,
      "scope": "3 frame dari storyboard statis Lark. Standard clickTag, backup image. Rush, V1 diminta sebelum Jumat.",
      "delivery_item": "ZIP HTML5 + backup image; final dikirim setelah sign-off.",
      "preview_link": "https://oakandpine.xyz/preview/caf/20261018/",
      "pricing_note": "Rush $350 untuk 18 aset; Sarah langsung setuju. Persiapkan dari awal: clickTag + file AI per ukuran (AI master 18 artboard sempat crash).",
      "created_at": "2026-10-09T00:00:00.000Z"
    }
  ],
  "logs": [
    {
      "id": "seed-l14",
      "client_id": "seed-c2",
      "order_id": "seed-o8",
      "type": "chat",
      "date": "2026-04-15",
      "content": "Sarah dari agensi kreatif minta 10 ukuran HTML5 + backup GIF, lalu naik jadi 20 aset (2 versi). Saya kutip $150 lalu $280 untuk 20 banner dengan 4 ronde amend. Spesifikasi The Trade Desk: clickTAG, primary HTML 100 KB, initial load 300 KB. Sarah belum paham HTML5, saya jelaskan bahwa client melihat lewat link preview.",
      "reference_link": "",
      "meta": {},
      "created_at": "2026-04-15T00:00:00.000Z"
    },
    {
      "id": "seed-l15",
      "client_id": "seed-c2",
      "order_id": "seed-o8",
      "type": "note",
      "date": "2026-04-23",
      "content": "Offer $280 dibuat. Salah set delivery 1 hari, saya minta perpanjangan 5 hari. Imagery dan copy masih berubah beberapa kali (foto AstraZeneca, copy Landsec, spesifikasi skin kiri/kanan).",
      "reference_link": "",
      "meta": {},
      "created_at": "2026-04-23T00:00:00.000Z"
    },
    {
      "id": "seed-l16",
      "client_id": "seed-c2",
      "order_id": "seed-o8",
      "type": "delivery",
      "date": "2026-04-27",
      "content": "Preview statis dan 2 banner animasi sampel. Animasi 12 detik. Foto diperluas pakai AI untuk ukuran ekstrem (120x600, 728x90). Sarah minta teks muncul langsung (bukan wipe), mark \"Better giving\" sekaligus, plus CTA button \"Start your story today\".",
      "reference_link": "https://oakandpine.xyz/preview/caf/20260427/static/",
      "meta": {},
      "created_at": "2026-04-27T00:00:00.000Z"
    },
    {
      "id": "seed-l17",
      "client_id": "seed-c2",
      "order_id": "seed-o8",
      "type": "revision",
      "date": "2026-04-28",
      "content": "Salah paham desain mark + CTA: Sarah minta mark \"Better giving starts here\" asli, tombol putih teks hijau tua di bawahnya, tanpa shimmer dan tanpa ikon kursor. Perlu 3 putaran. Pelajaran: konfirmasi referensi visual sebelum membuat versi baru.",
      "reference_link": "",
      "meta": {},
      "created_at": "2026-04-28T00:00:00.000Z"
    },
    {
      "id": "seed-l18",
      "client_id": "seed-c2",
      "order_id": "seed-o8",
      "type": "revision",
      "date": "2026-05-05",
      "content": "Delapan amends copy di preview statis (AstraZeneca 728x90/970x250, Barbara, Landsec, Rosie+Marie) dan perubahan ukuran 460x500 menjadi 460x1500. Preview diperbarui sebelum approval client.",
      "reference_link": "",
      "meta": {},
      "created_at": "2026-05-05T00:00:00.000Z"
    },
    {
      "id": "seed-l19",
      "client_id": "seed-c2",
      "order_id": "seed-o8",
      "type": "revision",
      "date": "2026-05-06",
      "content": "Client minta logo CAF tetap ada di 3 scene, lockup BGSH dilepas dari tepi di scene 3, ukuran lockup lebih besar, tombol AstraZeneca hijau. Desainer Sarah tidak bisa membuka file PDF/AI saya; akhirnya memakai file asli. Statis disetujui malam itu.",
      "reference_link": "",
      "meta": {},
      "created_at": "2026-05-06T00:00:00.000Z"
    },
    {
      "id": "seed-l20",
      "client_id": "seed-c2",
      "order_id": "seed-o9",
      "type": "chat",
      "date": "2026-05-08",
      "content": "Tweak animasi (dua baris tampil bersamaan, urutan Landsec, sinkronisasi Rosie+Marie), lalu tombol \"Find out more\" jadi hijau untuk semua. Extra fee $100 naik jadi $150, disetujui Sarah. Sign-off client 8 Mei.",
      "reference_link": "",
      "meta": {},
      "created_at": "2026-05-08T00:00:00.000Z"
    },
    {
      "id": "seed-l21",
      "client_id": "seed-c2",
      "order_id": "seed-o8",
      "type": "revision",
      "date": "2026-05-09",
      "content": "Client menemukan clickTag hilang. Landing page: https://www.cafonline.org/campaign/better-giving-starts-here. Saya tambahkan clickTag ke semua aset hari itu juga. PELAJARAN: clickTag harus ada di setiap delivery.",
      "reference_link": "https://www.cafonline.org/campaign/better-giving-starts-here",
      "meta": {},
      "created_at": "2026-05-09T00:00:00.000Z"
    },
    {
      "id": "seed-l22",
      "client_id": "seed-c2",
      "order_id": "seed-o10",
      "type": "chat",
      "date": "2026-10-06",
      "content": "Sarah repeat: batch BGSH2, 2 konsep x 9 ukuran = 18 aset, brief mendadak. Saya kutip $350 rush, V1 sebelum Jumat. File dari storyboard statis (PDF 38 MB). Offer dibuat 9 Oktober, dibayar hari yang sama.",
      "reference_link": "",
      "meta": {},
      "created_at": "2026-10-06T00:00:00.000Z"
    },
    {
      "id": "seed-l23",
      "client_id": "seed-c2",
      "order_id": "seed-o10",
      "type": "delivery",
      "date": "2026-10-13",
      "content": "V1 dikirim, client review sampai akhir hari. Sarah menilai V1 sempurna. Sarah menyuruh tidak lembur.",
      "reference_link": "",
      "meta": {},
      "created_at": "2026-10-13T00:00:00.000Z"
    },
    {
      "id": "seed-l24",
      "client_id": "seed-c2",
      "order_id": "seed-o10",
      "type": "revision",
      "date": "2026-10-16",
      "content": "Revisi: 300x250 body copy dan logo digeser menjauh dari bahu di foto; end card 320x50 dan 300x50 diganti; gunakan foto GettyImages-2229666665 edited2 untuk 120x600, 160x600, 300x600, 320x480. AI master 18 artboard sering crash di laptop saya; minta file per ukuran. V2 dikirim 18 Oktober.",
      "reference_link": "https://oakandpine.xyz/preview/caf/20261018/",
      "meta": {},
      "created_at": "2026-10-16T00:00:00.000Z"
    },
    {
      "id": "seed-l25",
      "client_id": "seed-c2",
      "order_id": "seed-o10",
      "type": "note",
      "date": "2026-10-20",
      "content": "Aset sign-off. Sarah minta format delivery sama dengan proyek lalu dan cek ulang clickTag. Janji final package 21 Oktober. TODO: pastikan clickTAG (case-sensitive) ada di semua ZIP dan link landing page dari Sarah.",
      "reference_link": "",
      "meta": {},
      "created_at": "2026-10-20T00:00:00.000Z"
    }
  ]
});
