label splashscreen:
    call screen advertencia_adultos

    show screen loading

    pause 3.0

    hide screen loading with dissolve

    return

## Los image o bg de las escenas van aquí pero del PROLOGO DEL JUEGO!!!!

image bg prota = "images/prota/prologo/habitacion.jpg"


## Escena 01 - (Recuerden aplicar los image y show a los personajes que aparecen en esta escena no sean putos)##


# El juego comienza aquí.

label start:

    scene bg prota 

    # Presenta las líneas del diálogo.
    n "En un día cualquiera, nuestro pratagonista vaga sin motivacion alguna."
    
    p "Ahhh... qué flojera.... otro día de mierda..."

    n "Cabe mencionar que es alguien sin proposito... Osea un idiota..."

    n "De repente, una persona entra en la habitación."

    p "Eh??? Otra vez esta vieja..."

    show madre enojada at right_to_left

    m "¿¿¿COMO ES POSIBLE QUE NO HAS LIMPIADO ESTE BASURERO???"

    menu:
        "Ah, lo siento mamá...":
            p "Ah, lo siento mamá... Es que estoy cansado..."
            show madre angustiada at shake
            m "¿Y cansado de qué? Porque como yo lo veo estas muy feliz ahí tirado..."
        "Mamá, dejame en paz...":
            p "Mamá, dejame en paz... Es mi maldito cuarto y estoy cansado"
            show madre dolida at shake
            m "Que?? Cansado de qué???"
        "(Ignorarla y seguir mirando el celular)":
            p "..."
            show madre enojada at shake
            m "¿¡ME ESTÁS ESCUCHANDO!? ¡TE ESTOY HABLANDO!"
            p "Ah estoy cansado"

    p "De todo, colegio, quehaceres... lavar... ehhh... y otras cosas."

    show madre enojada at default_character

    m "¿Y qué es lo que haces todo el día? Porque como yo lo veo, no haces nada..."

    m "Ademas tú unica labor aquí... es no ser un flojo, ayudar en la casa, buscar un lugar para trabajar..."

    show madre incomoda at shake

    p " ¿Y qué es lo que hago? Pues... nada... no tengo ganas de hacer nada... y no tengo ganas de buscar trabajo..."

    p "Es que los libros tiene mucho texto para mi cerebro... y no me gusta leer... y no tengo ganas de leer... y no tengo ganas de hacer nada..."

    show madre dolida at shake

    m "No puedes estar hablando en serio..."

    m "..."

    show madre preocupada at inactive

    n "La madre se queda en silencio por un momento, sin saber qué decir..."

    n "Se percata del estado de su hijo, y se da cuenta de que no es normal lo que está pasando..."

    n "Ademas de que hay semen en la cama, y que el chico no se baña ni se cambia de ropa..."

    n "La ira de la madre se empieza a manifestar, y se da cuenta de que no puede seguir así..."

    show madre enojada2 at default_character

    m "SE ACABO!!!"

    show madre enojada at shake

    m "Yo no estoy para nada de acuerdo con tu actitud, y no voy a permitir que sigas así..."

    show madre enojada

    p "Ajam... ¿Y adonde crees que voy a ir, hmm?"

    p "Porque a lo que a mí concierne..."

    p "Ustedes deben mantenerme porque soy su hijo..."

    p "Ademas no es mí culpa que ustedes no se cuidaran..."

    show madre dolida at shake

    m "Y no voy a permitir que me hables así, ni que me faltes el respeto de esa manera..."

    show madre enojada2 at shake

    m "¿¿TE DÍ LA VIDA Y ASÍ ME LO AGRADECES??"

    show madre dolida

    p "¿Y qué? ¿Acaso me diste la vida para que me mantuvieras? No, me diste la vida para que yo viviera... y si no quieres mantenerme, pues no lo hagas... pero no me digas que te agradezca por darme la vida..."

    show madre dolida at shake

    m "¿¡QUEEEEEE!? ¿¡COMO TE ATREVES A DECIR ESO!? ¡¡TU ERES MI HIJO!!"

    show madre llorando at inactive
    

    n "Aparentemente, el chico no se da cuenta de lo que está diciendo, y no se da cuenta de que su madre es la única persona que lo mantiene..."

    n "Pero ya es muy tarde para que se de cuenta de eso, y el padre del chico se da cuenta de lo que está pasando..."

    show padre at shake 
    show madre llorando at shake, default_character

    f "¿¡QUE PASA AQUÍ!? ¿¡POR QUÉ ESTÁN GRITANDO!?"

    show padre at inactive
    show madre regañando at right, shake

    m "¡TU HIJO ES UN VAGO Y UN INGRATO! ¡NO HACE NADA EN LA CASA Y NO QUIERE BUSCAR TRABAJO!"

    show madre regañando at right, inactive

    n "El padre se da cuenta de que su hijo es un vago, y toma una decisión drástica para que el chico se de cuenta de lo que está pasando..."

    show padre at shake, default_character
    show madre preocupada at default_character

    f "Ya la oíste... largate por las buenas... o por las malas..."

    p "¿¡QUEEE!? ¿¡ME VAS A ECHAR DE LA CASA!? ¡¡TU ERES MI PADRE!!"

    show padre at shake
    show madre dolida at right, shake

    f "Dije... largarte... o por las buenas... o por las malas..."

    show madre angustiada at right_left
    show padre at left_center, shake

    p "Y qué haras??? hmm???"

    n "Solo dire que el golpe se lo merecía... vaya un narrador que rompe la cuarta pared... XD"

    n "Ajam, disculpen queridos lectores, pero hasta a mí me cae mal..."

    n "nuestro prota lastimosamente fue echado de su casa, por su conducta..."

    n "¿Qué será de nuestro protagonista ahora?"

    n "Nadie lo sabe... De hecho... ni el lo sabe, jejeje..."



    # Finaliza el juego:
    return
