# -*- coding: utf-8 -*-
from odoo import models, fields, api

class PasienDPJP(models.Model):
    _name = 'pasien.dpjp'
    _description = 'Formulir Keinginan Pasien Memilih DPJP'
    _inherits       = {
        'cdn.erm.base': 'rm_base_id',
        }
    _inherit        = [
        'mail.thread', 
        'mail.activity.mixin',
        'cdn.erm.mixin'
        ]
    rm_base_id      = fields.Many2one(comodel_name='cdn.erm.base', string='RM', required=True, ondelete='cascade')

    name = fields.Char(string='Nama Pasien', required=True, tracking=True)
    tanggal_lahir = fields.Date(string='Tanggal Lahir', required=True, tracking=True)
    bukti_diri = fields.Char(string='Bukti Diri / KTP', required=True, tracking=True)
    alamat = fields.Text(string='Alamat', required=True, tracking=True)

    # Relasi dengan pasien atau kontak (opsional)
    partner_id = fields.Many2one('res.partner', string='Pasien')

    # Informasi penanggung jawab
    penanggung_jawab_nama = fields.Char(string='Nama Penanggung Jawab', required=True, tracking=True)
    penanggung_jawab_hubungan = fields.Selection([
        ('diri_sendiri', 'Diri Sendiri'),
        ('suami', 'Suami'),
        ('istri', 'Istri'),
        ('ayah', 'Ayah'),
        ('ibu', 'Ibu'),
        ('anak', 'Anak'),
        ('kakak', 'Kakak'),
        ('adik', 'Adik'),
        ('teman', 'Teman'),
        ('kerabat', 'Kerabat'),
        ('lainnya', 'Lainnya')
    ], string='Hubungan dengan Pasien', required=True, tracking=True)
    penanggung_jawab_umur = fields.Integer(string='Umur Penanggung Jawab', tracking=True)
    penanggung_jawab_tanggal_lahir = fields.Date(string='Tanggal Lahir Penanggung Jawab', tracking=True)
    penanggung_jawab_no_rm = fields.Char(string='No. RM Penanggung Jawab', tracking=True)

    # Pernyataan persetujuan
    pernyataan_1 = fields.Boolean(
        string='Telah menerima dan memahami informasi mengenai dokter penanggung jawab pasien selama dirawat di Rumah Sakit.',
        default=False,
        tracking=True
    )
    pernyataan_2 = fields.Boolean(
        string='Berdasarkan hal tersebut di atas saya memilih dokter ... sebagai dokter penanggung jawab.',
        default=False,
        tracking=True
    )

    # Dokter yang dipilih
    dokter_dipilih_id = fields.Many2one('hr.employee', string='Dokter Penanggung Jawab yang Dipilih',
                                        domain=[('job_id.name', 'ilike', 'dokter')], tracking=True)

    # Tanda tangan & tanggal
    tanda_tangan_petugas = fields.Binary(string='Tanda Tangan Petugas')
    tanda_tangan_pasien = fields.Binary(string='Tanda Tangan Pasien/Penanggung Jawab')
    tanggal_penyataan = fields.Date(string='Tanggal Penyataan', default=fields.Date.today, tracking=True)

    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Dikonfirmasi'),
        ('done', 'Selesai')
    ], string='Status', default='draft', tracking=True)

    def action_confirm(self):
        self.state = 'confirmed'

    def action_done(self):
        self.state = 'done'

    def action_draft(self):
        self.state = 'draft'