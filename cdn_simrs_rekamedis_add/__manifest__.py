# -*- coding: utf-8 -*-
#
#  _  __                      _                           _____       _           _           _       
# | |/ /                     | |                         / ____|     | |         (_)         | |      
# | ' / __ _ _ __ _   _  __ _| |_ __ _ _ __ ___   __ _  | (___   ___ | |_   _ ___ _ _ __   __| | ___  
# |  < / _` | '__| | | |/ _` | __/ _` | '_ ` _ \ / _` |  \___ \ / _ \| | | | / __| | '_ \ / _` |/ _ \ 
# | . \ (_| | |  | |_| | (_| | || (_| | | | | | | (_| |  ____) | (_) | | |_| \__ \ | | | | (_| | (_) |
# |_|\_\__,_|_|   \__, |\__,_|\__\__,_|_| |_| |_|\__,_| |_____/ \___/|_|\__,_|___/_|_| |_|\__,_|\___/ 
#                  __/ |                                                                              
#                 |___/                                                                               
#

{
    'name': "Rekamedis SIMRS ADD",

    'summary': """
        Modul untuk Menambahkan SIMRS Rekamedis
    """,

    'description': """
        Modul untuk Menambahkan SIMRS Rekamedis
    """,

    'author'    : "Karyatama Solusindo",
    'website'   : "https://karyasolusi.id",
    'category'  : 'Services/SIMRS',
    'version'   : '0.1',
    'license'   : 'OPL-1',

    # any module necessary for this one to work correctly
    'depends': [
        'cdn_erm_base',
    ],

    # always loaded
    'data': [

        'security/ir.model.access.csv',
        'views/tess_rm.xml',
        'views/general_consent_views.xml',
        'views/rekonsiliasi_obat_transfer_views.xml',
        'views/dpjp_pemilihan_views.xml',
        'views/rekonsiliasi_obat_discharge_views.xml',


    ],
    # only loaded in demonstration mode
    'demo': [
        # 'demo/demo.xml',
    ],
    'application': True,
}