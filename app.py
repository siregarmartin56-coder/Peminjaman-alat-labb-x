app/
 └─ Http/
    └─ Controllers/
       └─ KatalogController.php

resources/
 └─ views/
    └─ katalog/
       └─ index.blade.php

routes/
 └─ web.php

database/
 └─ migrations/
 └─ seeders/
CREATE TABLE katalog_alat (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nama_alat VARCHAR(255),
  kategori VARCHAR(100),
  laboratorium VARCHAR(100),
  harga INT,
  gambar VARCHAR(255),
  deskripsi TEXT
);
use App\Http\Controllers\KatalogController;

Route::get('/katalog', [KatalogController::class, 'index']);
<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\Katalog;

class KatalogController extends Controller
{
    public function index(Request $request)
    {
        $query = Katalog::query();

        if ($request->search) {
            $query->where('nama_alat', 'like', '%' . $request->search . '%');
        }

        if ($request->kategori) {
            $query->where('kategori', $request->kategori);
        }

        $katalog = $query->paginate(9);

        return view('katalog.index', compact('katalog'));
    }
}
<form method="GET" action="/katalog">
  <input type="text" name="search" placeholder="Cari alat...">

  <select name="kategori">
    <option value="">Semua Kategori</option>
    <option value="Kimia">Kimia</option>
    <option value="Fisika">Fisika</option>
  </select>

  <button type="submit">Cari</button>
</form>

<div class="row">
@foreach ($katalog as $item)
  <div class="col-md-4">
    <div class="card">
      <img src="{{ asset('storage/'.$item->gambar) }}">
      <div class="card-body">
        <h5>{{ $item->nama_alat }}</h5>
        <p>{{ $item->laboratorium }}</p>
        <p>Rp {{ number_format($item->harga) }}</p>
      </div>
    </div>
  </div>
@endforeach
</div>

{{ $katalog->links() }}
fetch(`/katalog?search=${keyword}&kategori=${kategori}`)
  .then(res => res.text())
  .then(html => {
     document.getElementById("katalog").innerHTML = html;
  });
