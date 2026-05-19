import setuptools

with open('VERSION.txt', 'r') as f:
    version = f.read().strip()

setuptools.setup(
    name="odoo-addons-simetri-sinergi-id-ssi-appointment",
    description="Meta package for simetri-sinergi-id-ssi-appointment Odoo addons",
    version=version,
    install_requires=[
        'odoo-addon-ssi_appointment>=15.0dev,<15.1dev',
        'odoo-addon-ssi_appointment_request>=15.0dev,<15.1dev',
    ],
    classifiers=[
        'Programming Language :: Python',
        'Framework :: Odoo',
        'Framework :: Odoo :: 15.0',
    ]
)
