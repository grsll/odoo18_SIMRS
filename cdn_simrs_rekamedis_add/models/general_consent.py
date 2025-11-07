# cdn_simrs_rekamedis_add/models/persetujuan_umum.py

from odoo import _, api, fields, models

class PersetujuanUmum(models.Model):
    _name = 'cdn.persetujuan.umum'
    _description = 'Persetujuan Umum / General Consent'
    _inherits = {
        'cdn.erm.base': 'rm_base_id',
    }
    _inherit = [
        'mail.thread',
        'mail.activity.mixin',
        'cdn.erm.mixin'  # jika ada; jika tidak, hapus baris ini
    ]

    rm_base_id = fields.Many2one(
        comodel_name='cdn.erm.base',
        string='RM',
        required=True,
        ondelete='cascade'
    )

    # === DATA PENANDA TANGAN ===
    nama_penanda_tangan = fields.Char(string='Nama', required=True)
    jenis_kelamin_penanda_tangan = fields.Selection([
        ('L', 'Laki-laki'),
        ('P', 'Perempuan')
    ], string='L/P', required=True)
    tanggal_lahir_penanda_tangan = fields.Date(string='Tanggal Lahir')
    umur_penanda_tangan = fields.Integer(string='Umur')
    alamat_penanda_tangan = fields.Text(string='Alamat')
    no_telepon_penanda_tangan = fields.Char(string='No. Telepon')

    # === DATA PASIEN ===
    nama_pasien = fields.Char(string='Nama Pasien', required=True)
    jenis_kelamin_pasien = fields.Selection([
        ('L', 'Laki-laki'),
        ('P', 'Perempuan')
    ], string='L/P Pasien', required=True)
    tanggal_lahir_pasien = fields.Date(string='Tanggal Lahir Pasien')
    umur_pasien = fields.Integer(string='Umur Pasien')
    no_telepon_pasien = fields.Char(string='No. Telepon Pasien')
    no_rm_pasien = fields.Char(string='No. RM Pasien')

    # Hubungan dengan pasien
    hubungan_dengan_pasien = fields.Selection([
        ('diri_sendiri', 'Diri Sendiri'),
        ('istri', 'Istri'),
        ('suami', 'Suami'),
        ('anak', 'Anak'),
        ('ayah', 'Ayah'),
        ('ibu', 'Ibu'),
        ('lainnya', 'Lainnya')
    ], string='Hubungan dengan Pasien', required=True)

    # === TANDA TANGAN ===
    ttd_petugas_rumah_sakit = fields.Binary(string='Tanda Tangan Petugas Rumah Sakit')
    ttd_penanda_tangan = fields.Binary(string='Tanda Tangan Penanda Tangan')

    # Status tracking
    state = fields.Selection([
        ('draft', 'Draft'),
        ('signed', 'Ditandatangani'),
        ('cancelled', 'Dibatalkan')
    ], string='Status', default='draft', tracking=True)

    # Computed fields
    display_name = fields.Char(compute='_compute_display_name', store=True)

    @api.depends('nama_penanda_tangan', 'nama_pasien')
    def _compute_display_name(self):
        for rec in self:
            rec.display_name = f"{rec.nama_penanda_tangan or ''} - {rec.nama_pasien or ''}"