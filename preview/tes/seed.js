/**
 * seed.js — penggabung data awal. Tidak berisi data sendiri.
 * Setiap klien punya file sendiri di folder data/ (data/<username>.js) yang mendaftar ke
 * window.LogbookClientData. File ini menggabungkan semuanya menjadi window.SEED_DATA,
 * yang dipakai app.js hanya kalau data masih kosong. Format sama dengan hasil exportAll().
 * Catatan: field "revisions" dan "rating" di data awal adalah perkiraan dari chat; sesuaikan kalau perlu.
 * Hapus seed.js, folder data/, dan <script>-nya di index.html kalau tidak butuh data awal.
 */
(function () {
  const parts = window.LogbookClientData || [];
  window.SEED_DATA = {
    clients: parts.flatMap((p) => p.clients || []),
    orders: parts.flatMap((p) => p.orders || []),
    logs: parts.flatMap((p) => p.logs || []),
  };
})();
