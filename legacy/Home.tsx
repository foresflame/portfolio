import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { Separator } from "@/components/ui/separator";
import { Download, Mail, Linkedin, ExternalLink, Award, Users, TrendingUp, Code2 } from "lucide-react";
import { useState } from "react";

export default function Home() {
  const [imageError, setImageError] = useState(false);

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-white to-slate-50">
      {/* Navigation */}
      <nav className="sticky top-0 z-50 bg-white/80 backdrop-blur-md border-b border-slate-200">
        <div className="container py-4 flex justify-between items-center">
          <div className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-blue-800 bg-clip-text text-transparent">
            JEU
          </div>
          <div className="flex gap-6 items-center">
            <a href="#experiencia" className="text-sm font-medium text-slate-600 hover:text-blue-600 transition">
              Experiencia
            </a>
            <a href="#proyectos" className="text-sm font-medium text-slate-600 hover:text-blue-600 transition">
              Proyectos
            </a>
            <a href="#habilidades" className="text-sm font-medium text-slate-600 hover:text-blue-600 transition">
              Habilidades
            </a>
            <a href="#contacto" className="text-sm font-medium text-slate-600 hover:text-blue-600 transition">
              Contacto
            </a>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="container py-20 lg:py-32">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
          {/* Left Content */}
          <div className="space-y-8">
            <div className="space-y-4">
              <div className="inline-block px-4 py-2 bg-blue-100 text-blue-700 rounded-full text-sm font-semibold">
                Director Creativo • Estratega de Marca
              </div>
              <h1 className="text-5xl lg:text-6xl font-bold text-slate-900 leading-tight">
                Jorge Ezequiel Uc Vázquez
              </h1>
              <p className="text-xl text-slate-600 leading-relaxed">
                Director Creativo Senior con <span className="font-semibold text-blue-600">10 años de experiencia</span> liderando equipos multidisciplinarios. Especialista en <span className="font-semibold">posicionamiento de marca, generación de leads de alto valor y ejecución de campañas integradas</span> que generan resultados medibles.
              </p>
            </div>

            <div className="flex flex-wrap gap-4">
              <Button size="lg" className="bg-blue-600 hover:bg-blue-700 text-white gap-2">
                <Download className="w-4 h-4" />
                Descargar CV
              </Button>
              <Button size="lg" variant="outline" className="gap-2">
                <Mail className="w-4 h-4" />
                Contactar
              </Button>
            </div>

            {/* Stats */}
            <div className="grid grid-cols-3 gap-6 pt-8">
              <div className="space-y-2">
                <div className="text-3xl font-bold text-blue-600">10+</div>
                <p className="text-sm text-slate-600">Años de Experiencia</p>
              </div>
              <div className="space-y-2">
                <div className="text-3xl font-bold text-blue-600">13+</div>
                <p className="text-sm text-slate-600">Personas Lideradas</p>
              </div>
              <div className="space-y-2">
                <div className="text-3xl font-bold text-blue-600">$14M+</div>
                <p className="text-sm text-slate-600">Leads Generados</p>
              </div>
            </div>
          </div>

          {/* Right - Profile Image */}
          <div className="flex justify-center lg:justify-end">
            <div className="relative w-80 h-96 rounded-2xl overflow-hidden shadow-2xl">
              {!imageError ? (
                <img
                  src="/manus-storage/WhatsAppImage2024-01-15at10.29.40p.m._cf894b14.jpeg"
                  alt="Jorge Ezequiel Uc Vázquez"
                  className="w-full h-full object-cover"
                  onError={() => setImageError(true)}
                />
              ) : (
                <div className="w-full h-full bg-gradient-to-br from-blue-400 to-blue-600 flex items-center justify-center">
                  <span className="text-white text-center px-4">
                    <div className="text-6xl font-bold mb-2">JEU</div>
                    <p className="text-sm">Director Creativo</p>
                  </span>
                </div>
              )}
              <div className="absolute inset-0 bg-gradient-to-t from-black/20 to-transparent"></div>
            </div>
          </div>
        </div>
      </section>

      {/* Experiencia Section */}
      <section id="experiencia" className="bg-white py-20 lg:py-32">
        <div className="container">
          <div className="space-y-4 mb-16">
            <h2 className="text-4xl font-bold text-slate-900">Experiencia Laboral</h2>
            <p className="text-lg text-slate-600">Una trayectoria de crecimiento consistente en liderazgo creativo y estrategia de marketing</p>
          </div>

          <div className="space-y-8">
            {/* Bancorp */}
            <Card className="p-8 border-l-4 border-l-blue-600 hover:shadow-lg transition">
              <div className="flex justify-between items-start mb-4">
                <div>
                  <h3 className="text-2xl font-bold text-slate-900">Director Creativo</h3>
                  <p className="text-blue-600 font-semibold mt-1">Bancorp • Mérida, Yucatán</p>
                </div>
                <span className="text-sm bg-blue-100 text-blue-700 px-4 py-2 rounded-full font-semibold">
                  Junio 2023 - Presente (23 meses)
                </span>
              </div>
              <p className="text-slate-600 mb-4">
                Liderazgo integral de equipos creativos y de marketing. Dirijo 13+ personas incluyendo editores de video, desarrolladores UX/UI, copywriters, analistas de datos y especialistas en publicidad digital.
              </p>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mt-6">
                <div className="bg-slate-50 p-4 rounded-lg">
                  <p className="text-sm text-slate-600 mb-1">Carshop - Automotriz</p>
                  <p className="font-bold text-slate-900">200+ leads calificados</p>
                </div>
                <div className="bg-slate-50 p-4 rounded-lg">
                  <p className="text-sm text-slate-600 mb-1">Proyectos Inmobiliarios</p>
                  <p className="font-bold text-slate-900">$14M+ en valor de leads</p>
                </div>
              </div>
            </Card>

            {/* Capillas Señoriales */}
            <Card className="p-8 border-l-4 border-l-purple-600 hover:shadow-lg transition">
              <div className="flex justify-between items-start mb-4">
                <div>
                  <h3 className="text-2xl font-bold text-slate-900">Líder Creativo</h3>
                  <p className="text-purple-600 font-semibold mt-1">Capillas Señoriales Corporación de Servicio • Mérida, Yucatán</p>
                </div>
                <span className="text-sm bg-purple-100 text-purple-700 px-4 py-2 rounded-full font-semibold">
                  Julio 2022 - Marzo 2024 (20 meses)
                </span>
              </div>
              <p className="text-slate-600 mb-4">
                Líder Creativo en empresa funeraria más grande de Guatemala. Supervisé generación de contenidos y lideré reposicionamiento de marca en mercado mexicano.
              </p>
              <div className="bg-slate-50 p-4 rounded-lg">
                <p className="text-sm text-slate-600 mb-2">Logros Principales:</p>
                <ul className="space-y-1 text-slate-700">
                  <li>✓ Posicionamiento como una de las mejores opciones en servicios funerarios</li>
                  <li>✓ Desarrollo de producto innovador: Cementerios del Mar (perlas funerarias)</li>
                  <li>✓ Penetración exitosa en mercado mexicano altamente competitivo</li>
                </ul>
              </div>
            </Card>

            {/* Comonsens */}
            <Card className="p-8 border-l-4 border-l-green-600 hover:shadow-lg transition">
              <div className="flex justify-between items-start mb-4">
                <div>
                  <h3 className="text-2xl font-bold text-slate-900">Líder Creativo</h3>
                  <p className="text-green-600 font-semibold mt-1">Comonsens • Mérida, Yucatán</p>
                </div>
                <span className="text-sm bg-green-100 text-green-700 px-4 py-2 rounded-full font-semibold">
                  Marzo - Junio 2024 (3-4 meses)
                </span>
              </div>
              <p className="text-slate-600">
                Agencia de marketing digital especializada en desarrollos inmobiliarios. Dirección de equipo de arte y transición a responsabilidades de marketing. Inicio de carrera como mercadólogo.
              </p>
            </Card>

            {/* Consejo de Ciencia */}
            <Card className="p-8 border-l-4 border-l-orange-600 hover:shadow-lg transition">
              <div className="flex justify-between items-start mb-4">
                <div>
                  <h3 className="text-2xl font-bold text-slate-900">Diseñador Gráfico & Líder de Equipo Creativo</h3>
                  <p className="text-orange-600 font-semibold mt-1">Consejo de Ciencia de Campeche</p>
                </div>
                <span className="text-sm bg-orange-100 text-orange-700 px-4 py-2 rounded-full font-semibold">
                  2016 - Julio 2022 (6+ años)
                </span>
              </div>
              <p className="text-slate-600">
                Punto de partida de carrera profesional. Diseño gráfico para comunicación institucional y liderazgo progresivo del equipo creativo. Base sólida en diseño gráfico y gestión creativa.
              </p>
            </Card>
          </div>
        </div>
      </section>

      {/* Proyectos Section */}
      <section id="proyectos" className="container py-20 lg:py-32">
        <div className="space-y-4 mb-16">
          <h2 className="text-4xl font-bold text-slate-900">Proyectos Destacados</h2>
          <p className="text-lg text-slate-600">Casos de éxito que demuestran impacto estratégico y resultados medibles</p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          {/* Carshop */}
          <Card className="overflow-hidden hover:shadow-xl transition group">
            <div className="h-48 bg-gradient-to-br from-red-500 to-red-700 flex items-center justify-center">
              <div className="text-center text-white">
                <TrendingUp className="w-12 h-12 mx-auto mb-2 opacity-80" />
                <p className="font-bold">Carshop</p>
              </div>
            </div>
            <div className="p-6 space-y-4">
              <div>
                <h3 className="text-xl font-bold text-slate-900">Carshop - Automotriz</h3>
                <p className="text-sm text-slate-600 mt-1">Plataforma de venta de autos seminuevos</p>
              </div>
              <p className="text-slate-700">
                Campaña "Los Seminuevos Más Nuevo" con presencia en Meta Ads, Google Ads, TikTok Ads y TV Azteca.
              </p>
              <div className="bg-blue-50 p-4 rounded-lg">
                <p className="text-sm text-slate-600 mb-1">Resultado Principal</p>
                <p className="text-2xl font-bold text-blue-600">200+ leads calificados</p>
              </div>
              <Button variant="outline" size="sm" className="w-full gap-2">
                Ver Proyecto <ExternalLink className="w-4 h-4" />
              </Button>
            </div>
          </Card>

          {/* Blas Cancún */}
          <Card className="overflow-hidden hover:shadow-xl transition group">
            <div className="h-48 bg-gradient-to-br from-cyan-500 to-blue-600 flex items-center justify-center">
              <div className="text-center text-white">
                <Award className="w-12 h-12 mx-auto mb-2 opacity-80" />
                <p className="font-bold">Blas Cancún</p>
              </div>
            </div>
            <div className="p-6 space-y-4">
              <div>
                <h3 className="text-xl font-bold text-slate-900">Blas Cancún</h3>
                <p className="text-sm text-slate-600 mt-1">Proyecto Inmobiliario de Lujo</p>
              </div>
              <p className="text-slate-700">
                Departamentos frente al mar en Puerto Cancún. Reconocimiento internacional en arquitectura residencial.
              </p>
              <div className="bg-blue-50 p-4 rounded-lg">
                <p className="text-sm text-slate-600 mb-1">Reconocimiento</p>
                <p className="text-lg font-bold text-blue-600">Award Winner 2025-2026</p>
                <p className="text-xs text-slate-600 mt-1">Central & South America Property Awards</p>
              </div>
              <Button variant="outline" size="sm" className="w-full gap-2">
                Ver Proyecto <ExternalLink className="w-4 h-4" />
              </Button>
            </div>
          </Card>

          {/* Eme Red Hospitalaria */}
          <Card className="overflow-hidden hover:shadow-xl transition group">
            <div className="h-48 bg-gradient-to-br from-green-500 to-emerald-600 flex items-center justify-center">
              <div className="text-center text-white">
                <TrendingUp className="w-12 h-12 mx-auto mb-2 opacity-80" />
                <p className="font-bold">Eme Red</p>
              </div>
            </div>
            <div className="p-6 space-y-4">
              <div>
                <h3 className="text-xl font-bold text-slate-900">Eme Red Hospitalaria</h3>
                <p className="text-sm text-slate-600 mt-1">Red Hospitalaria Integral</p>
              </div>
              <p className="text-slate-700">
                Red hospitalaria con múltiples especialidades y servicios médicos de calidad. Venta total del proyecto.
              </p>
              <div className="bg-green-50 p-4 rounded-lg">
                <p className="text-sm text-slate-600 mb-1">Resultado</p>
                <p className="text-2xl font-bold text-green-600">100% Vendido</p>
              </div>
              <Button variant="outline" size="sm" className="w-full gap-2">
                Ver Proyecto <ExternalLink className="w-4 h-4" />
              </Button>
            </div>
          </Card>

          {/* Light Towers */}
          <Card className="overflow-hidden hover:shadow-xl transition group">
            <div className="h-48 bg-gradient-to-br from-amber-500 to-orange-600 flex items-center justify-center">
              <div className="text-center text-white">
                <TrendingUp className="w-12 h-12 mx-auto mb-2 opacity-80" />
                <p className="font-bold">Light Towers</p>
              </div>
            </div>
            <div className="p-6 space-y-4">
              <div>
                <h3 className="text-xl font-bold text-slate-900">Light Towers</h3>
                <p className="text-sm text-slate-600 mt-1">Proyecto Inmobiliario</p>
              </div>
              <p className="text-slate-700">
                Proyecto inmobiliario con diseño arquitectónico de Pininfarina. Posicionamiento exitoso en mercado.
              </p>
              <div className="bg-amber-50 p-4 rounded-lg">
                <p className="text-sm text-slate-600 mb-1">Avance de Venta</p>
                <p className="text-2xl font-bold text-amber-600">70% Vendido</p>
              </div>
              <Button variant="outline" size="sm" className="w-full gap-2">
                Ver Proyecto <ExternalLink className="w-4 h-4" />
              </Button>
            </div>
          </Card>

          {/* Cementerios del Mar */}
          <Card className="overflow-hidden hover:shadow-xl transition group md:col-span-2">
            <div className="h-48 bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center">
              <div className="text-center text-white">
                <Award className="w-12 h-12 mx-auto mb-2 opacity-80" />
                <p className="font-bold">Innovación</p>
              </div>
            </div>
            <div className="p-6 space-y-4">
              <div>
                <h3 className="text-xl font-bold text-slate-900">Cementerios del Mar - Capillas Señoriales</h3>
                <p className="text-sm text-slate-600 mt-1">Producto Innovador en Servicios Funerarios</p>
              </div>
              <p className="text-slate-700">
                Servicio innovador de perlas funerarias sumergidas en arrecifes memoriales en playas de Mérida y Cancún. Diferenciación de marca y impacto ambiental positivo.
              </p>
              <div className="bg-indigo-50 p-4 rounded-lg">
                <p className="text-sm text-slate-600 mb-1">Impacto</p>
                <p className="font-bold text-indigo-600">Posicionamiento como empresa innovadora en sector funerario</p>
              </div>
              <Button variant="outline" size="sm" className="w-full gap-2">
                Ver Proyecto <ExternalLink className="w-4 h-4" />
              </Button>
            </div>
          </Card>
        </div>
      </section>

      {/* Habilidades Section */}
      <section id="habilidades" className="bg-slate-900 text-white py-20 lg:py-32">
        <div className="container">
          <div className="space-y-4 mb-16">
            <h2 className="text-4xl font-bold">Habilidades y Herramientas</h2>
            <p className="text-lg text-slate-300">Dominio de tecnologías y plataformas clave para marketing digital y liderazgo creativo</p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            {/* Liderazgo */}
            <div className="space-y-4">
              <div className="flex items-center gap-3 mb-4">
                <Users className="w-6 h-6 text-blue-400" />
                <h3 className="text-2xl font-bold">Liderazgo</h3>
              </div>
              <ul className="space-y-2 text-slate-300">
                <li>✓ Liderazgo de equipos multidisciplinarios (13+ personas)</li>
                <li>✓ Gestión de equipos creativos y de marketing</li>
                <li>✓ Construcción de equipos desde cero</li>
                <li>✓ Toma de decisiones estratégica</li>
              </ul>
            </div>

            {/* Marketing Digital */}
            <div className="space-y-4">
              <div className="flex items-center gap-3 mb-4">
                <TrendingUp className="w-6 h-6 text-green-400" />
                <h3 className="text-2xl font-bold">Marketing Digital</h3>
              </div>
              <ul className="space-y-2 text-slate-300">
                <li>✓ Meta Ads (Facebook, Instagram)</li>
                <li>✓ Google Ads y Google Analytics</li>
                <li>✓ TikTok Ads</li>
                <li>✓ Campañas integradas multicanal</li>
              </ul>
            </div>

            {/* Diseño y Creatividad */}
            <div className="space-y-4">
              <div className="flex items-center gap-3 mb-4">
                <Code2 className="w-6 h-6 text-purple-400" />
                <h3 className="text-2xl font-bold">Diseño & Creatividad</h3>
              </div>
              <ul className="space-y-2 text-slate-300">
                <li>✓ Adobe Photoshop, Illustrator, Premiere Pro</li>
                <li>✓ Adobe After Effects, InDesign</li>
                <li>✓ Identidad visual y branding</li>
                <li>✓ Diseño editorial y comunicación visual</li>
              </ul>
            </div>

            {/* Herramientas */}
            <div className="space-y-4">
              <div className="flex items-center gap-3 mb-4">
                <Award className="w-6 h-6 text-yellow-400" />
                <h3 className="text-2xl font-bold">Herramientas</h3>
              </div>
              <ul className="space-y-2 text-slate-300">
                <li>✓ Asana, Monday.com (Gestión de proyectos)</li>
                <li>✓ HubSpot, GoHighLevel, Sicop (CRM)</li>
                <li>✓ Integraciones de redes sociales</li>
                <li>✓ Formación: Miami Ad School (Planning & Estrategia)</li>
              </ul>
            </div>
          </div>
        </div>
      </section>

      {/* Contacto Section */}
      <section id="contacto" className="container py-20 lg:py-32">
        <div className="max-w-2xl mx-auto text-center space-y-8">
          <div className="space-y-4">
            <h2 className="text-4xl font-bold text-slate-900">¿Listo para colaborar?</h2>
            <p className="text-lg text-slate-600">
              Estoy disponible para nuevas oportunidades y proyectos desafiantes. Contáctame para discutir cómo puedo contribuir a tu equipo.
            </p>
          </div>

          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Button size="lg" className="bg-blue-600 hover:bg-blue-700 text-white gap-2">
              <Mail className="w-4 h-4" />
              Enviar Correo
            </Button>
            <Button size="lg" variant="outline" className="gap-2">
              <Linkedin className="w-4 h-4" />
              LinkedIn
            </Button>
          </div>

          <Separator className="my-8" />

          <div className="space-y-4 text-slate-600">
            <p className="font-semibold">Jorge Ezequiel Uc Vázquez</p>
            <p>Mérida, Yucatán • México</p>
            <p>Disponible para proyectos remotos y presenciales</p>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-slate-900 text-slate-400 py-8 border-t border-slate-800">
        <div className="container flex justify-between items-center">
          <p className="text-sm">© 2026 Jorge Ezequiel Uc Vázquez. Todos los derechos reservados.</p>
          <p className="text-sm">Portafolio Profesional</p>
        </div>
      </footer>
    </div>
  );
}
