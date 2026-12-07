# DevizulMeu — descărcări și actualizări

Acest repository conține **doar distribuția publică** a aplicației Windows DevizulMeu.
Codul sursă este păstrat într-un repository privat separat.

## Instalare

Descarcă instalatorul Windows x64 din [ultima versiune](https://github.com/raducostelcristian-design/devizulmeu-releases/releases/latest).
Nu este necesar un cont GitHub sau OneDrive pentru descărcare ori actualizare.

Aplicația rulează local; datele, conturile și devizele sunt păstrate pe calculatorul utilizatorului.
La prima pornire îți creezi propriul administrator. Nu există parolă implicită.

## Actualizări

Începând cu versiunea **1.0.4**, folosește **Setări și backup → Verifică versiunea**.
Canalul de actualizări este inclus în aplicație; nu se configurează foldere sau adrese.
Înainte de actualizare, aplicația verifică SHA-256 și creează un backup local.

Instalările 1.0.0, 1.0.1 și 1.0.2 necesită instalarea manuală a kitului curent o singură dată.
Conturile, firma și devizele sunt păstrate. Ulterior, actualizările vin prin canalul global.

Kitul nu are certificat comercial de semnare a codului. Asistența AI locală este opțională;
Ollama și modelul AI se instalează separat.

## Contact

Cristian Radu · cristian.radu@vecinidevis.ro · 0784 546 895


## Publicarea unei versiuni (pentru autor)

Copiază kitul verificat și `latest.json` generate în `payload/`, actualizează `NOTES.md`,
apoi commit și Push. GitHub Actions verifică amprenta, creează un draft Release, verifică
asset-urile încărcate și publică versiunea stabilă. Nu încărca sursele aplicației sau date ale clienților.
Licențele componentelor distribuite sunt în `licenses/`.


## Facturare 1.1.0

Facturi din deviz sau manual, centralizare, încasări, storno 380 și fluxuri ANAF Manual/Automat.
Instrucțiuni: [Facturare și e-Factura](EFACTURA.txt).
Componente și condiții de distribuire: [Notificări de licență](NOTIFICARI-LICENTE.txt).
Kitul nu conține jetoane sau acreditări ale altor aplicații.
