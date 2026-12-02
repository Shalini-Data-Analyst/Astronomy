from django.core.management.base import BaseCommand
from core.models import CelestialObject
DATA = [
("Mercury","Planet","The smallest planet and closest to the Sun. Its cratered surface experiences extreme temperature swings.","57.9 million km","4,879 km"),
("Venus","Planet","A thick carbon dioxide atmosphere and sulfuric-acid clouds cloak Venus, the hottest planet.","108.2 million km","12,104 km"),
("Earth","Planet","Our home world, with liquid water on its surface and a known diversity of life.","149.6 million km","12,742 km"),
("Mars","Planet","The red planet has ancient river valleys, volcanoes and polar ice.","227.9 million km","6,779 km"),
("Jupiter","Planet","The largest planet, known for its cloud bands and Great Red Spot.","778.6 million km","139,820 km"),
("Saturn","Planet","A gas giant surrounded by spectacular rings made of icy and rocky particles.","1.43 billion km","116,460 km"),
("Uranus","Planet","An ice giant with a dramatically tilted rotation axis and faint rings.","2.87 billion km","50,724 km"),
("Neptune","Planet","A distant ice giant with powerful winds and a deep blue appearance.","4.50 billion km","49,244 km"),
("Moon","Moon","Earth's natural satellite and the only celestial body humans have visited beyond Earth.","384,400 km","3,474 km"),
("Europa","Moon","Jupiter's icy moon is thought to hide a global ocean beneath its crust.","628 million km from Earth (approx.)","3,122 km"),
("Ganymede","Moon","The largest moon in the Solar System and the only known moon with its own magnetic field.","628 million km from Earth (approx.)","5,268 km"),
("Titan","Moon","Saturn's moon has a dense atmosphere and lakes of liquid hydrocarbons.","1.4 billion km from Earth (approx.)","5,150 km"),
("Enceladus","Moon","A small icy moon of Saturn that ejects water-rich plumes into space.","1.3 billion km from Earth (approx.)","504 km"),
("Io","Moon","Jupiter's moon is the most volcanically active known world.","628 million km from Earth (approx.)","3,643 km"),
("Callisto","Moon","A heavily cratered moon of Jupiter with an ancient surface.","628 million km from Earth (approx.)","4,821 km"),
("Phobos","Moon","One of Mars' two small moons, orbiting close to the planet.","Mars system","22.5 km"),
("Deimos","Moon","The smaller and more distant of Mars' two moons.","Mars system","12.4 km"),
("Sun","Star","The star at the center of our Solar System, powering life on Earth.","149.6 million km","1.39 million km"),
("Sirius","Star","The brightest star in Earth's night sky, a binary system in Canis Major.","8.6 light-years","Approx. 2.4 million km (primary)"),
("Betelgeuse","Star","A red supergiant in Orion, notable for its enormous size and variable brightness.","Approx. 550 light-years","Variable"),
("Proxima Centauri","Star","The closest known star to the Sun and part of the Alpha Centauri system.","4.24 light-years","Approx. 200,000 km"),
("Polaris","Star","The North Star, a Cepheid variable in a multiple-star system.","Approx. 430 light-years","Approx. 6 million km"),
("Andromeda Galaxy","Galaxy","A large spiral galaxy and the nearest major galaxy to the Milky Way.","2.5 million light-years","Approx. 220,000 light-years"),
("Milky Way","Galaxy","Our home galaxy, a barred spiral containing billions of stars.","We are inside it","Approx. 100,000 light-years"),
("Triangulum Galaxy","Galaxy","A nearby spiral galaxy and member of the Local Group.","2.7 million light-years","Approx. 60,000 light-years"),
("Whirlpool Galaxy","Galaxy","A grand-design spiral galaxy interacting with a smaller companion.","23 million light-years","Approx. 76,000 light-years"),
("Pluto","Dwarf Planet","A distant dwarf planet with mountains, glaciers and a thin atmosphere.","5.9 billion km (average)","2,377 km"),
("Ceres","Dwarf Planet","The largest object in the asteroid belt, with evidence of briny activity.","413 million km (average)","940 km"),
("Eris","Dwarf Planet","A distant dwarf planet in the scattered disc, similar in size to Pluto.","10 billion km (approx.)","2,326 km"),
("Haumea","Dwarf Planet","A rapidly rotating dwarf planet with an elongated shape and rings.","7.7 billion km (approx.)","Approx. 1,600 km"),
("Makemake","Dwarf Planet","A distant dwarf planet in the Kuiper Belt.","7.9 billion km (approx.)","Approx. 1,430 km"),
("Vesta","Asteroid","One of the largest bodies in the asteroid belt and a differentiated world.","326 million km (average)","525 km"),
("Bennu","Asteroid","A near-Earth asteroid studied by the OSIRIS-REx sample-return mission.","Varies","Approx. 500 m"),
("Halley's Comet","Comet","A famous periodic comet that returns to the inner Solar System about every 76 years.","Varies","Approx. 11 km"),
("67P/Churyumov-Gerasimenko","Comet","A comet explored by ESA's Rosetta spacecraft and Philae lander.","Varies","Approx. 4 km"),
("Orion Nebula","Nebula","A nearby star-forming region visible in the constellation Orion.","1,344 light-years","Approx. 24 light-years"),
("Crab Nebula","Nebula","A supernova remnant containing a pulsar, observed across many wavelengths.","6,500 light-years","Approx. 11 light-years"),
("Pleiades","Star Cluster","An open cluster of young stars, also known as the Seven Sisters.","444 light-years","Approx. 13 light-years"),
("Omega Centauri","Star Cluster","A massive globular cluster containing millions of stars.","17,000 light-years","Approx. 150 light-years"),
("Kepler-186f","Planet","An exoplanet orbiting a red dwarf star, notable for its Earth-sized dimensions.","492 light-years","Approx. 1.1 Earth radii"),
("TRAPPIST-1e","Planet","An Earth-sized exoplanet in the TRAPPIST-1 system, a target of atmospheric studies.","40 light-years","Approx. 0.92 Earth radii"),
]
class Command(BaseCommand):
    help = "Populate the Astronomy catalog with illustrative sample records."
    def handle(self, *args, **kwargs):
        count=0
        for name,category,description,distance,diameter in DATA:
            obj,created=CelestialObject.objects.get_or_create(name=name, defaults={"category":category,"description":description,"distance":distance,"diameter":diameter,"featured":name in ["Earth","Saturn","Mars","Andromeda Galaxy","Sun"]})
            count+=created
        self.stdout.write(self.style.SUCCESS(f"Seeded {count} new records. Total catalog records: {CelestialObject.objects.count()}"))
