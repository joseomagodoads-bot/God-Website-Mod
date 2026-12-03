/**
 * Dados de referência fornecidos por José Kawan em brand_fonts_100.js.
 * Extração dos exports de dados; os helpers com defaults automáticos não são distribuídos.
 * Fonte, disponibilidade, licença e atribuições de marcas NÃO foram verificadas online.
 * Pesos, fallbacks, recomendações e razões registradas são sugestões do arquivo original.
 * Consulte scripts/brand.mjs para busca e contraste recalculado; identidade do cliente prevalece.
 */

export const DEFAULT_FONTS_BY_ROLE = {
  "marca": "Montserrat",
  "subtitulo": "Plus Jakarta Sans",
  "texto": "Inter"
};

export const RECOMMENDED_PAIRINGS = {
  "tech_saas": {
    "marca": "Space Grotesk",
    "subtitulo": "Plus Jakarta Sans",
    "texto": "Inter"
  },
  "luxo_editorial": {
    "marca": "Playfair Display",
    "subtitulo": "Lora",
    "texto": "Source Serif 4"
  },
  "corporativo": {
    "marca": "Montserrat",
    "subtitulo": "Raleway",
    "texto": "Open Sans"
  },
  "criativo_bold": {
    "marca": "Syne",
    "subtitulo": "Outfit",
    "texto": "DM Sans"
  },
  "impacto_varejo": {
    "marca": "Bebas Neue",
    "subtitulo": "Barlow Condensed",
    "texto": "Roboto"
  },
  "minimalista": {
    "marca": "Bricolage Grotesque",
    "subtitulo": "Urbanist",
    "texto": "Manrope"
  },
  "dev_dados": {
    "marca": "Chakra Petch",
    "subtitulo": "JetBrains Mono",
    "texto": "IBM Plex Sans"
  },
  "alta_costura": {
    "marca": "Bodoni Moda",
    "subtitulo": "Josefin Sans",
    "texto": "Lato"
  }
};

export const FONT_CATALOG = [
  {
    "id": 1,
    "name": "Montserrat",
    "role": "marca",
    "category": "sans-serif",
    "weights": [
      400,
      600,
      700,
      800,
      900
    ],
    "vibe": "geometrica, moderna, corporativa",
    "cssFamily": "'Montserrat', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Montserrat:wght@400;600;700;800;900"
  },
  {
    "id": 2,
    "name": "Bebas Neue",
    "role": "marca",
    "category": "display",
    "weights": [
      400
    ],
    "vibe": "condensada, impacto, esportiva",
    "cssFamily": "'Bebas Neue', Impact, 'Arial Black', 'Segoe UI', sans-serif",
    "googleFontsParam": "Bebas+Neue:wght@400"
  },
  {
    "id": 3,
    "name": "Oswald",
    "role": "marca",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "condensada, editorial, forte",
    "cssFamily": "'Oswald', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Oswald:wght@400;500;600;700"
  },
  {
    "id": 4,
    "name": "Playfair Display",
    "role": "marca",
    "category": "serif",
    "weights": [
      400,
      600,
      700,
      800,
      900
    ],
    "vibe": "luxo, editorial, elegante",
    "cssFamily": "'Playfair Display', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Playfair+Display:wght@400;600;700;800;900"
  },
  {
    "id": 5,
    "name": "Syne",
    "role": "marca",
    "category": "sans-serif",
    "weights": [
      500,
      600,
      700,
      800
    ],
    "vibe": "criativa, vanguardista, tech",
    "cssFamily": "'Syne', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Syne:wght@500;600;700;800"
  },
  {
    "id": 6,
    "name": "Space Grotesk",
    "role": "marca",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "tech, startup, futurista",
    "cssFamily": "'Space Grotesk', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Space+Grotesk:wght@400;500;600;700"
  },
  {
    "id": 7,
    "name": "Anton",
    "role": "marca",
    "category": "sans-serif",
    "weights": [
      400
    ],
    "vibe": "pesada, chamativa, anuncios",
    "cssFamily": "'Anton', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Anton:wght@400"
  },
  {
    "id": 8,
    "name": "Cinzel",
    "role": "marca",
    "category": "serif",
    "weights": [
      400,
      600,
      700,
      800
    ],
    "vibe": "classica, luxo, institucional",
    "cssFamily": "'Cinzel', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Cinzel:wght@400;600;700;800"
  },
  {
    "id": 9,
    "name": "Abril Fatface",
    "role": "marca",
    "category": "display",
    "weights": [
      400
    ],
    "vibe": "moda, alto contraste, editorial",
    "cssFamily": "'Abril Fatface', Impact, 'Arial Black', 'Segoe UI', sans-serif",
    "googleFontsParam": "Abril+Fatface:wght@400"
  },
  {
    "id": 10,
    "name": "Bodoni Moda",
    "role": "marca",
    "category": "serif",
    "weights": [
      400,
      600,
      700,
      800
    ],
    "vibe": "alta costura, sofisticada, revista",
    "cssFamily": "'Bodoni Moda', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Bodoni+Moda:wght@400;600;700;800"
  },
  {
    "id": 11,
    "name": "Unbounded",
    "role": "marca",
    "category": "sans-serif",
    "weights": [
      400,
      600,
      700,
      800
    ],
    "vibe": "web3, ousada, larga",
    "cssFamily": "'Unbounded', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Unbounded:wght@400;600;700;800"
  },
  {
    "id": 12,
    "name": "Bricolage Grotesque",
    "role": "marca",
    "category": "sans-serif",
    "weights": [
      400,
      600,
      700,
      800
    ],
    "vibe": "expressiva, contemporanea, marca",
    "cssFamily": "'Bricolage Grotesque', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Bricolage+Grotesque:wght@400;600;700;800"
  },
  {
    "id": 13,
    "name": "Fraunces",
    "role": "marca",
    "category": "serif",
    "weights": [
      400,
      600,
      700,
      800
    ],
    "vibe": "organica, editorial, artesanal",
    "cssFamily": "'Fraunces', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Fraunces:wght@400;600;700;800"
  },
  {
    "id": 14,
    "name": "Righteous",
    "role": "marca",
    "category": "display",
    "weights": [
      400
    ],
    "vibe": "retro, arredondada, tech",
    "cssFamily": "'Righteous', Impact, 'Arial Black', 'Segoe UI', sans-serif",
    "googleFontsParam": "Righteous:wght@400"
  },
  {
    "id": 15,
    "name": "Orbitron",
    "role": "marca",
    "category": "sans-serif",
    "weights": [
      400,
      600,
      700,
      800
    ],
    "vibe": "sci-fi, gaming, futurista",
    "cssFamily": "'Orbitron', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Orbitron:wght@400;600;700;800"
  },
  {
    "id": 16,
    "name": "Archivo Black",
    "role": "marca",
    "category": "sans-serif",
    "weights": [
      400
    ],
    "vibe": "bold, urbana, manchete",
    "cssFamily": "'Archivo Black', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Archivo+Black:wght@400"
  },
  {
    "id": 17,
    "name": "Cormorant Garamond",
    "role": "marca",
    "category": "serif",
    "weights": [
      400,
      600,
      700
    ],
    "vibe": "refinada, luxo, gastronomia",
    "cssFamily": "'Cormorant Garamond', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Cormorant+Garamond:wght@400;600;700"
  },
  {
    "id": 18,
    "name": "Prata",
    "role": "marca",
    "category": "serif",
    "weights": [
      400
    ],
    "vibe": "elegante, fina, beleza",
    "cssFamily": "'Prata', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Prata:wght@400"
  },
  {
    "id": 19,
    "name": "DM Serif Display",
    "role": "marca",
    "category": "serif",
    "weights": [
      400
    ],
    "vibe": "editorial, moderna, contraste",
    "cssFamily": "'DM Serif Display', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "DM+Serif+Display:wght@400"
  },
  {
    "id": 20,
    "name": "Yeseva One",
    "role": "marca",
    "category": "display",
    "weights": [
      400
    ],
    "vibe": "feminina, marcante, boutique",
    "cssFamily": "'Yeseva One', Impact, 'Arial Black', 'Segoe UI', sans-serif",
    "googleFontsParam": "Yeseva+One:wght@400"
  },
  {
    "id": 21,
    "name": "Alfa Slab One",
    "role": "marca",
    "category": "display",
    "weights": [
      400
    ],
    "vibe": "slab, pesada, cartaz",
    "cssFamily": "'Alfa Slab One', Impact, 'Arial Black', 'Segoe UI', sans-serif",
    "googleFontsParam": "Alfa+Slab+One:wght@400"
  },
  {
    "id": 22,
    "name": "Russo One",
    "role": "marca",
    "category": "sans-serif",
    "weights": [
      400
    ],
    "vibe": "esportes, automotivo, robusta",
    "cssFamily": "'Russo One', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Russo+One:wght@400"
  },
  {
    "id": 23,
    "name": "Chakra Petch",
    "role": "marca",
    "category": "sans-serif",
    "weights": [
      400,
      600,
      700
    ],
    "vibe": "tecnologica, angular, jogos",
    "cssFamily": "'Chakra Petch', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Chakra+Petch:wght@400;600;700"
  },
  {
    "id": 24,
    "name": "Audiowide",
    "role": "marca",
    "category": "display",
    "weights": [
      400
    ],
    "vibe": "eletronica, musica, futurista",
    "cssFamily": "'Audiowide', Impact, 'Arial Black', 'Segoe UI', sans-serif",
    "googleFontsParam": "Audiowide:wght@400"
  },
  {
    "id": 25,
    "name": "Syncopate",
    "role": "marca",
    "category": "sans-serif",
    "weights": [
      400,
      700
    ],
    "vibe": "caixa alta, minimalista, luxo tech",
    "cssFamily": "'Syncopate', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Syncopate:wght@400;700"
  },
  {
    "id": 26,
    "name": "Michroma",
    "role": "marca",
    "category": "sans-serif",
    "weights": [
      400
    ],
    "vibe": "industrial, automotivo, tech",
    "cssFamily": "'Michroma', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Michroma:wght@400"
  },
  {
    "id": 27,
    "name": "Black Ops One",
    "role": "marca",
    "category": "display",
    "weights": [
      400
    ],
    "vibe": "militar, stencil, impacto",
    "cssFamily": "'Black Ops One', Impact, 'Arial Black', 'Segoe UI', sans-serif",
    "googleFontsParam": "Black+Ops+One:wght@400"
  },
  {
    "id": 28,
    "name": "Staatliches",
    "role": "marca",
    "category": "display",
    "weights": [
      400
    ],
    "vibe": "poster, urbana, condensada",
    "cssFamily": "'Staatliches', Impact, 'Arial Black', 'Segoe UI', sans-serif",
    "googleFontsParam": "Staatliches:wght@400"
  },
  {
    "id": 29,
    "name": "Passion One",
    "role": "marca",
    "category": "display",
    "weights": [
      400,
      700,
      900
    ],
    "vibe": "vibrante, youtube, varejo",
    "cssFamily": "'Passion One', Impact, 'Arial Black', 'Segoe UI', sans-serif",
    "googleFontsParam": "Passion+One:wght@400;700;900"
  },
  {
    "id": 30,
    "name": "Bungee",
    "role": "marca",
    "category": "display",
    "weights": [
      400
    ],
    "vibe": "sinalizacao, criativa, jovem",
    "cssFamily": "'Bungee', Impact, 'Arial Black', 'Segoe UI', sans-serif",
    "googleFontsParam": "Bungee:wght@400"
  },
  {
    "id": 31,
    "name": "Pacifico",
    "role": "marca",
    "category": "handwriting",
    "weights": [
      400
    ],
    "vibe": "surf, descontraida, assinatura",
    "cssFamily": "'Pacifico', 'Brush Script MT', 'Segoe Script', cursive",
    "googleFontsParam": "Pacifico:wght@400"
  },
  {
    "id": 32,
    "name": "Lobster",
    "role": "marca",
    "category": "display",
    "weights": [
      400
    ],
    "vibe": "retro, gastronomia, casual",
    "cssFamily": "'Lobster', Impact, 'Arial Black', 'Segoe UI', sans-serif",
    "googleFontsParam": "Lobster:wght@400"
  },
  {
    "id": 33,
    "name": "Great Vibes",
    "role": "marca",
    "category": "handwriting",
    "weights": [
      400
    ],
    "vibe": "caligrafica, casamentos, luxo",
    "cssFamily": "'Great Vibes', 'Brush Script MT', 'Segoe Script', cursive",
    "googleFontsParam": "Great+Vibes:wght@400"
  },
  {
    "id": 34,
    "name": "Dancing Script",
    "role": "marca",
    "category": "handwriting",
    "weights": [
      400,
      600,
      700
    ],
    "vibe": "amigavel, artesanal, convites",
    "cssFamily": "'Dancing Script', 'Brush Script MT', 'Segoe Script', cursive",
    "googleFontsParam": "Dancing+Script:wght@400;600;700"
  },
  {
    "id": 35,
    "name": "Sacramento",
    "role": "marca",
    "category": "handwriting",
    "weights": [
      400
    ],
    "vibe": "monoline, delicada, assinatura",
    "cssFamily": "'Sacramento', 'Brush Script MT', 'Segoe Script', cursive",
    "googleFontsParam": "Sacramento:wght@400"
  },
  {
    "id": 36,
    "name": "Poppins",
    "role": "subtitulo",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "geometrica, amigavel, versatil",
    "cssFamily": "'Poppins', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Poppins:wght@400;500;600;700"
  },
  {
    "id": 37,
    "name": "Raleway",
    "role": "subtitulo",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "elegante, leve, institucional",
    "cssFamily": "'Raleway', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Raleway:wght@400;500;600;700"
  },
  {
    "id": 38,
    "name": "Plus Jakarta Sans",
    "role": "subtitulo",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "saas, moderna, limpa",
    "cssFamily": "'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Plus+Jakarta+Sans:wght@400;500;600;700"
  },
  {
    "id": 39,
    "name": "Outfit",
    "role": "subtitulo",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "geometrica, startup, atual",
    "cssFamily": "'Outfit', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Outfit:wght@400;500;600;700"
  },
  {
    "id": 40,
    "name": "Sora",
    "role": "subtitulo",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "fintech, tech, precisa",
    "cssFamily": "'Sora', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Sora:wght@400;500;600;700"
  },
  {
    "id": 41,
    "name": "Urbanist",
    "role": "subtitulo",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "minimalista, clean, design",
    "cssFamily": "'Urbanist', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Urbanist:wght@400;500;600;700"
  },
  {
    "id": 42,
    "name": "Josefin Sans",
    "role": "subtitulo",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "geometrica, fashion, vintage",
    "cssFamily": "'Josefin Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Josefin+Sans:wght@400;500;600;700"
  },
  {
    "id": 43,
    "name": "Quicksand",
    "role": "subtitulo",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "arredondada, suave, bem-estar",
    "cssFamily": "'Quicksand', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Quicksand:wght@400;500;600;700"
  },
  {
    "id": 44,
    "name": "Kanit",
    "role": "subtitulo",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "dinamica, esportiva, moderna",
    "cssFamily": "'Kanit', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Kanit:wght@400;500;600;700"
  },
  {
    "id": 45,
    "name": "Barlow Condensed",
    "role": "subtitulo",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "compacta, tecnica, dashboards",
    "cssFamily": "'Barlow Condensed', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Barlow+Condensed:wght@400;500;600;700"
  },
  {
    "id": 46,
    "name": "Rajdhani",
    "role": "subtitulo",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "quadrada, tech, futurista",
    "cssFamily": "'Rajdhani', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Rajdhani:wght@400;500;600;700"
  },
  {
    "id": 47,
    "name": "Exo 2",
    "role": "subtitulo",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "inovacao, ciencia, tech",
    "cssFamily": "'Exo 2', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Exo+2:wght@400;500;600;700"
  },
  {
    "id": 48,
    "name": "Titillium Web",
    "role": "subtitulo",
    "category": "sans-serif",
    "weights": [
      400,
      600,
      700
    ],
    "vibe": "corporativa, engenharia, web",
    "cssFamily": "'Titillium Web', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Titillium+Web:wght@400;600;700"
  },
  {
    "id": 49,
    "name": "Lexend",
    "role": "subtitulo",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "alta legibilidade, educacao, clean",
    "cssFamily": "'Lexend', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Lexend:wght@400;500;600;700"
  },
  {
    "id": 50,
    "name": "Epilogue",
    "role": "subtitulo",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "editorial, contemporanea, forte",
    "cssFamily": "'Epilogue', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Epilogue:wght@400;500;600;700"
  },
  {
    "id": 51,
    "name": "Red Hat Display",
    "role": "subtitulo",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "enterprise, clara, confiavel",
    "cssFamily": "'Red Hat Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Red+Hat+Display:wght@400;500;600;700"
  },
  {
    "id": 52,
    "name": "Jost",
    "role": "subtitulo",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "futura-style, arquitetura, clean",
    "cssFamily": "'Jost', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Jost:wght@400;500;600;700"
  },
  {
    "id": 53,
    "name": "Comfortaa",
    "role": "subtitulo",
    "category": "display",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "arredondada, jovem, apps",
    "cssFamily": "'Comfortaa', Impact, 'Arial Black', 'Segoe UI', sans-serif",
    "googleFontsParam": "Comfortaa:wght@400;500;600;700"
  },
  {
    "id": 54,
    "name": "Lora",
    "role": "subtitulo",
    "category": "serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "editorial, equilibrada, blogs",
    "cssFamily": "'Lora', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Lora:wght@400;500;600;700"
  },
  {
    "id": 55,
    "name": "Merriweather",
    "role": "subtitulo",
    "category": "serif",
    "weights": [
      400,
      700
    ],
    "vibe": "jornalistica, leitura, classica",
    "cssFamily": "'Merriweather', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Merriweather:wght@400;700"
  },
  {
    "id": 56,
    "name": "Libre Baskerville",
    "role": "subtitulo",
    "category": "serif",
    "weights": [
      400,
      700
    ],
    "vibe": "tradicional, juridica, livros",
    "cssFamily": "'Libre Baskerville', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Libre+Baskerville:wght@400;700"
  },
  {
    "id": 57,
    "name": "EB Garamond",
    "role": "subtitulo",
    "category": "serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "academica, elegante, editorial",
    "cssFamily": "'EB Garamond', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "EB+Garamond:wght@400;500;600;700"
  },
  {
    "id": 58,
    "name": "Spectral",
    "role": "subtitulo",
    "category": "serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "digital, refinada, artigos",
    "cssFamily": "'Spectral', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Spectral:wght@400;500;600;700"
  },
  {
    "id": 59,
    "name": "Bitter",
    "role": "subtitulo",
    "category": "serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "slab, moderna, telas",
    "cssFamily": "'Bitter', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Bitter:wght@400;500;600;700"
  },
  {
    "id": 60,
    "name": "Arvo",
    "role": "subtitulo",
    "category": "serif",
    "weights": [
      400,
      700
    ],
    "vibe": "geometrica, slab, destaque",
    "cssFamily": "'Arvo', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Arvo:wght@400;700"
  },
  {
    "id": 61,
    "name": "Roboto Slab",
    "role": "subtitulo",
    "category": "serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "versatil, tecnica, editorial",
    "cssFamily": "'Roboto Slab', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Roboto+Slab:wght@400;500;600;700"
  },
  {
    "id": 62,
    "name": "Zilla Slab",
    "role": "subtitulo",
    "category": "serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "contemporanea, tech editorial",
    "cssFamily": "'Zilla Slab', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Zilla+Slab:wght@400;500;600;700"
  },
  {
    "id": 63,
    "name": "JetBrains Mono",
    "role": "subtitulo",
    "category": "monospace",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "codigo, dev, dados",
    "cssFamily": "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace",
    "googleFontsParam": "JetBrains+Mono:wght@400;500;600;700"
  },
  {
    "id": 64,
    "name": "Space Mono",
    "role": "subtitulo",
    "category": "monospace",
    "weights": [
      400,
      700
    ],
    "vibe": "editorial tech, brutalista, labels",
    "cssFamily": "'Space Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace",
    "googleFontsParam": "Space+Mono:wght@400;700"
  },
  {
    "id": 65,
    "name": "IBM Plex Mono",
    "role": "subtitulo",
    "category": "monospace",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "corporativa, tecnica, tabelas",
    "cssFamily": "'IBM Plex Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace",
    "googleFontsParam": "IBM+Plex+Mono:wght@400;500;600;700"
  },
  {
    "id": 66,
    "name": "Inter",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "padrao ui, neutra, legivel",
    "cssFamily": "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Inter:wght@400;500;600;700"
  },
  {
    "id": 67,
    "name": "Roboto",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      700
    ],
    "vibe": "universal, android, limpa",
    "cssFamily": "'Roboto', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Roboto:wght@400;500;700"
  },
  {
    "id": 68,
    "name": "Open Sans",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "humanista, amigavel, web",
    "cssFamily": "'Open Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Open+Sans:wght@400;500;600;700"
  },
  {
    "id": 69,
    "name": "Lato",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      700
    ],
    "vibe": "corporativa, suave, equilibrada",
    "cssFamily": "'Lato', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Lato:wght@400;700"
  },
  {
    "id": 70,
    "name": "DM Sans",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "minimalista, saas, geometrica",
    "cssFamily": "'DM Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "DM+Sans:wght@400;500;600;700"
  },
  {
    "id": 71,
    "name": "Manrope",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "moderna, interfaces, numeros",
    "cssFamily": "'Manrope', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Manrope:wght@400;500;600;700"
  },
  {
    "id": 72,
    "name": "Work Sans",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "otimizada tela, limpa, versatil",
    "cssFamily": "'Work Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Work+Sans:wght@400;500;600;700"
  },
  {
    "id": 73,
    "name": "Nunito",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "arredondada, educacao, acolhedora",
    "cssFamily": "'Nunito', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Nunito:wght@400;500;600;700"
  },
  {
    "id": 74,
    "name": "Nunito Sans",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "neutra, produtos digitais, clara",
    "cssFamily": "'Nunito Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Nunito+Sans:wght@400;500;600;700"
  },
  {
    "id": 75,
    "name": "Source Sans 3",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "adobe, documentacao, leitura",
    "cssFamily": "'Source Sans 3', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Source+Sans+3:wght@400;500;600;700"
  },
  {
    "id": 76,
    "name": "IBM Plex Sans",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "enterprise, precisa, tecnica",
    "cssFamily": "'IBM Plex Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "IBM+Plex+Sans:wght@400;500;600;700"
  },
  {
    "id": 77,
    "name": "Mulish",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "minimalista, leve, moderna",
    "cssFamily": "'Mulish', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Mulish:wght@400;500;600;700"
  },
  {
    "id": 78,
    "name": "Rubik",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "cantos suaves, apps, moderna",
    "cssFamily": "'Rubik', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Rubik:wght@400;500;600;700"
  },
  {
    "id": 79,
    "name": "Karla",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "grotesca, personalidade, clean",
    "cssFamily": "'Karla', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Karla:wght@400;500;600;700"
  },
  {
    "id": 80,
    "name": "Barlow",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "funcional, limpa, sinalizacao",
    "cssFamily": "'Barlow', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Barlow:wght@400;500;600;700"
  },
  {
    "id": 81,
    "name": "Figtree",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "amigavel, geometrica, ui",
    "cssFamily": "'Figtree', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Figtree:wght@400;500;600;700"
  },
  {
    "id": 82,
    "name": "Albert Sans",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "contemporanea, limpa, leitura",
    "cssFamily": "'Albert Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Albert+Sans:wght@400;500;600;700"
  },
  {
    "id": 83,
    "name": "Public Sans",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "institucional, acessivel, neutra",
    "cssFamily": "'Public Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Public+Sans:wght@400;500;600;700"
  },
  {
    "id": 84,
    "name": "Heebo",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "clara, objetiva, corporativa",
    "cssFamily": "'Heebo', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Heebo:wght@400;500;600;700"
  },
  {
    "id": 85,
    "name": "Hind",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "ui, textos longos, equilibrada",
    "cssFamily": "'Hind', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Hind:wght@400;500;600;700"
  },
  {
    "id": 86,
    "name": "Cabin",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "humanista, moderna, leve",
    "cssFamily": "'Cabin', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Cabin:wght@400;500;600;700"
  },
  {
    "id": 87,
    "name": "PT Sans",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      700
    ],
    "vibe": "editorial, clara, versatil",
    "cssFamily": "'PT Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "PT+Sans:wght@400;700"
  },
  {
    "id": 88,
    "name": "Noto Sans",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "multilingue, universal, segura",
    "cssFamily": "'Noto Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Noto+Sans:wght@400;500;600;700"
  },
  {
    "id": 89,
    "name": "Fira Sans",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "mozilla, legivel, tecnica",
    "cssFamily": "'Fira Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Fira+Sans:wght@400;500;600;700"
  },
  {
    "id": 90,
    "name": "Archivo",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "grotesca, editorial, solida",
    "cssFamily": "'Archivo', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Archivo:wght@400;500;600;700"
  },
  {
    "id": 91,
    "name": "Assistant",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "clean, moderna, interfaces",
    "cssFamily": "'Assistant', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Assistant:wght@400;500;600;700"
  },
  {
    "id": 92,
    "name": "Asap",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "padronizada, telas, compacta",
    "cssFamily": "'Asap', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Asap:wght@400;500;600;700"
  },
  {
    "id": 93,
    "name": "Catamaran",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "suave, amigavel, digital",
    "cssFamily": "'Catamaran', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Catamaran:wght@400;500;600;700"
  },
  {
    "id": 94,
    "name": "Oxygen",
    "role": "texto",
    "category": "sans-serif",
    "weights": [
      400,
      700
    ],
    "vibe": "desktop, web, limpa",
    "cssFamily": "'Oxygen', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "googleFontsParam": "Oxygen:wght@400;700"
  },
  {
    "id": 95,
    "name": "Source Serif 4",
    "role": "texto",
    "category": "serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "leitura longa, artigos, livros",
    "cssFamily": "'Source Serif 4', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Source+Serif+4:wght@400;500;600;700"
  },
  {
    "id": 96,
    "name": "Crimson Pro",
    "role": "texto",
    "category": "serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "editorial, elegante, textos",
    "cssFamily": "'Crimson Pro', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Crimson+Pro:wght@400;500;600;700"
  },
  {
    "id": 97,
    "name": "PT Serif",
    "role": "texto",
    "category": "serif",
    "weights": [
      400,
      700
    ],
    "vibe": "classica, jornais, relatorios",
    "cssFamily": "'PT Serif', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "PT+Serif:wght@400;700"
  },
  {
    "id": 98,
    "name": "Noto Serif",
    "role": "texto",
    "category": "serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "universal, segura, academica",
    "cssFamily": "'Noto Serif', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Noto+Serif:wght@400;500;600;700"
  },
  {
    "id": 99,
    "name": "Newsreader",
    "role": "texto",
    "category": "serif",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "revistas, leitura digital, refinada",
    "cssFamily": "'Newsreader', Georgia, 'Times New Roman', Times, serif",
    "googleFontsParam": "Newsreader:wght@400;500;600;700"
  },
  {
    "id": 100,
    "name": "Fira Code",
    "role": "texto",
    "category": "monospace",
    "weights": [
      400,
      500,
      600,
      700
    ],
    "vibe": "blocos de codigo, tecnico, ligaduras",
    "cssFamily": "'Fira Code', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace",
    "googleFontsParam": "Fira+Code:wght@400;500;600;700"
  }
];

