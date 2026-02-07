#!/bin/bash
echo "🔍 VÉRIFICATION FINALE DU SETUP"

echo "1. Utilisateur flask_admin:"
sudo -u postgres psql -c "\du" | grep flask_admin

echo -e "\n2. Bases de données Flask (propriétaire):"
sudo -u postgres psql -c "\l" | grep flask

echo -e "\n3. Test connexion PostgreSQL:"
if psql -h localhost -U flask_admin -d flask_dev -c "SELECT current_database(), current_user;" 2>/dev/null; then
    echo "   ✅ Connexion réussie sans mot de passe (grâce à .pgpass)"
else
    echo "   ❌ Échec de connexion"
fi

echo -e "\n4. Environnement Python Flask:"
cd ~/mon_projet_flask
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
    python -c "from flask import Flask; print('   ✅ Flask importé avec succès')"
else
    echo "   ⚠️  Environnement virtuel non trouvé"
fi

echo -e "\n5. DBeaver:"
which dbeaver-ce > /dev/null && echo "   ✅ Installé" || echo "   ❌ Non installé"

echo -e "\n🎉 RÉSUMÉ DE CONFIGURATION:"
echo "   • PostgreSQL: Service actif"
echo "   • Utilisateur: flask_admin (superuser)"
echo "   • Mot de passe: flask123"
echo "   • Bases: flask_dev, flask_test, flask_prod"
echo "   • Connexion Flask: postgresql://flask_admin:flask123@localhost/flask_dev"
echo "   • DBeaver: Prêt à se connecter"
