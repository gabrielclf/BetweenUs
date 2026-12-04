label main_route.scene_1:
    ## CENA 1: Boatos de sumiço de um veterano de Jogos Digitais
    scene bg classroom with fade

    # Isso vai ser meio chato, mas lá vamos nós...

    $ sec_name = "Amigo 1"
    sec "Você se lembra do Jhonatas?"
    $ sec_name = "Amigo 2"
    sec "Lembro, sim... A última vez que vi ele foi numa calourada. Depois desse evento, nunca mais..."
    $ sec_name = "Amigo 1"
    sec "Eu ouvi dizer que a polícia está procurando feito louca, mas até agora nada."
    $ sec_name = "Amigo 2"
    sec "Fico pensando na família dele... Devem estar arrasados."

    "..."

label main_route.scene_2:
    ## CENA 2: Carona e chegada no campus
    scene bg gui_room with fade

    play sound sfx_AlarmClock
    narrador "*Trimmmm!*"
    show guilherme pajamas_sleepy at char_leftmost with dissolve
    stop sound fadeout 0.2
    g "Poxa, queria mais 5 minutos..."
    $ sec_name = "Mãe"
    sec "Gui! Está na hora e o café tá pronto!"
    g "Caralho, já deu o horário..."
    sec "Não vou conseguir te dar carona hoje, então falei com a Ana e o Diego vai passar aqui pra te buscar."
    show guilherme pajamas_tired
    g "Ah, tá certo... Mas tem muitos anos que não converso com ele. Pode ser estranho..."

    scene bg house_outside with fade

    show guilherme at char_center with dissolve
    sec "Até logo! Boa sorte!"
    g "Tchau, mãe!"
    narrador "O carro não demora a chegar."

    scene bg car with fade

    show guilherme at char_leftmost
    show diego serious at char_rightmost
    with dissolve
    play music amb_CarInterior loop fadein 0.5
    g "Bom dia, Diego! E aí, como tá?"
    d "É né... Cumprindo minhas obrigações."
    show guilherme sad
    g "{=pensamento}\"Puts, podia ter ido andando.\""
    show guilherme smiling
    g "Ahh, qual curso que você tá fazendo mesmo?"
    narrador "Vejo Diego suspirar."
    d "Ah, Educação Física. Já tô no 5° semestre."

    menu:
        extend " "
        "\"Ah, você tá bem adiantado, né?\"":
            d "Não, pô! Tô na metade ainda."
            g "Ahhh, entendi."

        "\"Nossa, achei que você já tava quase terminando o curso.\"":
            d "Pô, que esculacho."
            show guilherme worried
            g "Ah, não foi isso que eu quis dizer..."
            show guilherme sad
            g "{=pensamento}\"Era melhor eu ter ficado calado...\""
            $ sum_relationship("diego", -10)
            show guilherme serious

        "\"Massa! Logo mais tá terminando.\"":
            show diego smiling
            d "Ah, espero que sim! O tempo passa rápido, você vai ver."
            show guilherme smiling
            g "Que bom! Você já tem planos pra depois da faculdade?"
            d "Sim! Inicialmente quero ser instrutor num clube aqui perto de casa, depois pretendo abrir o meu próprio."
            g "Nossa, que legal!"
            $ sum_relationship("diego", 10)

    narrador "Seguiu um momento de silêncio constrangedor... Então achei que seria uma boa ligar a rádio."
    show diego smiling
    show guilherme smiling
    narrador "Acho que o clima melhorou, Diego ficou animado e começou a falar sobre como aquela era uma das suas músicas favoritas."
    narrador "Percebi que a viagem não seria tão ruim assim."
    narrador "Quando chegamos na faculdade eu já sabia dois dos porquês dele gostar de \"Florence and the Machine\"."
    d "Ah, boa aula! Às 16h a gente se encontra aqui pra voltar."
    stop music fadeout 1

label main_route.scene_3:
    ## CENA 3: Final da Aula de Roteiro, indicação de bibliografia
    scene bg classroom with fade

    show guilherme:
        xalign 0.25
        xanchor 0.5
        zoom 0.55
        yalign 1.2
    show caio:
        xalign 0.75
        xanchor 0.5
        yalign 1.0
        zoom 0.6
    with dissolve

    play music amb_Classroom loop fadein 0.5

    caio "Certinho, minha gente? Terminamos por hoje."
    caio "Ah, Guilherme, você tinha pedido a bibliografia sobre arquétipos e tá aqui!"
    caio "Você pode usar o livro \"O Homem e seus Símbolos\" de Carl Jung, ou \"A Jornada do Herói\" de Joseph Campbell."
    caio "O de Jung você encontra na biblioteca, na seção de Psicologia."

    show guilherme:
        parallel:
            ease 0.2 zoom 0.6
        parallel:
            ease 0.2 yalign 1.0

    g "Ah! Professor! Muito obrigado! Vou lá agora mesmo."
    stop music fadeout 0.9

label main_route.scene_4:
    ## Scripts
    # Guilherme avança para a direita
    transform esbarra_guilherme_1:
        xoffset 0
        ease 0.8 xoffset 180
    transform esbarra_guilherme_2:
        ease 0.8 xoffset 360

    # Ramón vem da direita e avança até o Guilherme
    transform entrada_ramon:
        xoffset 900
        ease 0.7 xoffset -220

    # Recuo do Guilherme, partindo da posição do impacto
    transform recuo_guilherme:
        parallel:
            ease 0.08 yoffset -30
            ease 0.12 yoffset 0
        parallel:
            xoffset 360
            #ease 0.08 xoffset 145
            ease 0.12 xoffset 60

    # Recuo do Ramón, partindo da posição do impacto
    transform recuo_ramon:
        parallel:
            ease 0.08 yoffset -30
            ease 0.12 yoffset 0
        parallel:
            xoffset -220
            #ease 0.08 xoffset -220
            ease 0.12 xoffset -80

    ## CENA 4: Biblioteca, Livro
    scene bg library with fade

    play music amb_ClassesHall loop fadein 0.5

    show guilherme at char_leftmost, esbarra_guilherme_1 with dissolve
    g "{=pensamento}\"Considerar que o livro que preciso está na sessão de psicologia me tirou uma risadinha.\""
    show guilherme at char_leftmost, esbarra_guilherme_2
    g "{=pensamento}\"Veja bem, quando que pensaram que para criar algo como o Mario Kart eu precisaria ter a noção mínima de como isso impactaria na mente de alguém? É realmente um…\""

    show ramon serious at char_rightmost, entrada_ramon
    $ renpy.pause(0.6, hard=True)
    
    show guilherme at char_leftmost, recuo_guilherme
    show ramon at char_rightmost, recuo_ramon
    with hpunch

    show guilherme scared
    show ramon disoriented
    narrador "{=grito}*BAM!*"

    g "Ahn?"
    show ramon stressed
    r "Merda!"
    show guilherme serious
    g "Desculpa..."
    show guilherme worried
    narrador "Foi a única coisa que consegui pronunciar enquanto olhava o rapaz, não me lembro dele, mas agora claramente não me esqueceria..."
    narrador "Embora seu claro descontentamento tenha me feito desviar os olhos, e no chão, por alguma ironia do destino, estava o livro que eu precisava..."
    narrador "Me abaixei para pegar."
    show guilherme serious
    show ramon serious
    r "Obrigado...?"
    show guilherme smiling
    g "Eu estava procurando exatamente esse livro!"
    r "E eu com isso? Esse é o único exemplar e eu peguei."

    menu:
        extend " "

        "\"Só tem esse?!\"":
            r "Foi o que eu disse."
            show guilherme serious
            g "Ah..."

        "\"Ah... Beleza então, pode ficar.\"":
            r "Ótimo."
            r "Você pode acompanhar no site da biblioteca se o livro tá disponível ou não."
            g "Ah, não sabia. Vou ficar de olho nisso."
            $ sum_relationship("ramon", 5)

        "\"Acho que eu preciso mais que você!\"":
            show ramon stressed
            r "Que parte você não entendeu que só tem um livro e eu peguei ele?"
            show guilherme serious
            g "Nossa, que grosseria!"
            r "..."
            $ sum_relationship("ramon", -5)

    show ramon serious
    r "Você não é de Psicologia, é?"
    show guilherme smiling
    g "Não, eu sou de Jogos Digitais!"
    r "Jogos Digitais? Eu nem sabia que isso era um curso. Pra que matéria você vai usar o livro de Jung?"
    g "Pra matéria de Roteiro e Storyboard. Estamos estudando arquétipos pra criação de personagens."
    r "Ahhh... Faz sentido. Parece interessante."
    g "Você é de Psicologia? Vi a guitarra e imaginei que seria do curso de música..."
    r "Sim, eu gosto de unir as duas coisas. Olha, eu preciso do livro agora pra uma avaliação. Mas posso te entregar no final da tarde. Me passa teu contato."
    stop music fadeout 0.9

label main_route.scene_5:
    ## CENA 5: Passeio pelo Campus

    scene bg uneb_dcv with fade

    show guilherme smiling at char_leftmost with dissolve

    g "{=pensamento}\"A volta às aulas traz sempre uma energia de \'tudo é possível\', as pessoas conversando, namorados se abraçando e o grupo das líderes de torcida parecendo que nunca havia tirado férias. É divertido, até mesmo espirituoso...\""
    narrador "Sentar me parecia uma boa ideia, até escutar um chamado. Poderia ser comigo ou não."
    narrador "O rapaz em questão vinha em minha direção, mas foi parado por umas duas pessoas no meio do caminho até finalmente chegar perto."

    show juliano smiling at char_rightmost with dissolve
    narrador "O sorriso em meu rosto era o claro convite de que ele poderia falar."

    show juliano holding_glasses_smiling
    j "Calouro? Acho que nunca te vi no campus."
    g "Sim, sou calouro no curso de Jogos Digitais!"
    j "Que tudo! Como funciona? Vocês fazem jogos tipo... O daquele menino com a espada?"
    g "Sim! Exatamente isso aí e um pouco mais. E você faz o quê?"
    show juliano smiling
    j "Eu sou de Publicidade e Propaganda, sou host do Jornal Universiário, já ouviu?"

    menu:
        extend " "

        "\"Eu não curto muito esse tipo de rádio.\"":
            show juliano serious
            j "Nossa... Mas você já deu uma chance pelo menos?"
            g "Não, não parei pra escutar ainda."
            $ sum_relationship("juliano", -10)

        "\"Ahh... Ainda não. Mas parece interessante!\"":
            j "Ah, você vai ter tempo, temos alguns quadros bem legais!"
            g "Posso escutar depois!"
            $ sum_relationship("juliano", 10)

        "\"Não, acabei de chegar aqui no campus, é o meu primeiro dia.\"":
            j "Ah, faz sentido."

    show juliano smiling
    if relationships["juliano"] <= 10:
        j "Precisa escutar! Posso te levar pra conhecer nossa sede mais tarde, vai que você tem algo a acrescentar sobre jogos na nossa pauta..."
    else:
        j "Precisa escutar! Gostei de você. Posso te levar pra conhecer nossa sede mais tarde, vai que você tem algo a acrescentar sobre jogos na nossa pauta..."
    g "Ah, eu ia adorar! A propósito, meu nome é Guilherme."
    j "Prazer, Guilherme! Eu me chamo Juliano."
    narrador "Seguir caminhando com o Juliano me deu ideia de como me localizar melhor no lugar, ele apontava os prédios e dizia onde eu poderia encontrar as coisas, de sala de impressão a café gratuito..."
    narrador "Era como se ali fosse apenas um palco para sua vida e tinha algo de interessante em sua familiaridade com o local e as coisas que sabia."
    narrador "Estava curioso quanto aos laboratórios de informática quando minha atenção foi dissipada pela informação de que havia um aluno desaparecido."
    j "Ah, eu preciso colher depoimentos sobre isso pra uma matéria pro jornal. Quer me acompanhar?"

label main_route.scene_6:
    ## CENA 6: Decisão 1
    scene black with fade
    g "{=pensamento}\"O que devo fazer?\""

    menu:
        extend " "
        "Ir coletar depoimentos sobre o garoto desaparecido com Juliano":
            jump juliano_route.scene_6_1
        "Ir encontrar Ramón para pegar o livro":
            jump ramon_route.scene_6_2
        "Voltar de carona com Diego":
            jump diego_route.scene_6_3

label main_route.scene_7:
    ## CENA 7: 
    scene bg uneb_dcv with fade

    show guilherme smiling at char_leftmost with dissolve
    g "{=pensamento}\"O dia foi bem cheio hoje. Game Design e Programação um seguido do outro... É interessante pensar na ligação das duas coisas e nas possibilidades de mecânicas e na implementação delas, mas preciso estudar mais.\""
    g "{=pensamento}\"Minhas aulas de hoje acabaram, pra voltar de carona preciso esperar o treino do Diego acabar pra... {w=1}Ué... {w=0.3}{nw}"
    show guilherme scared
    extend "{=pensamento}Tem um rapaz sentado meio desorientado ali... Com alguns hematomas...\""

    show ramon disoriented at char_rightmost with dissolve
    g "Ramón?? Ei, cara! O que aconteceu com você?"
    narrador "Ele levantou a cabeça lentamente e parece tentar me reconhecer. Ele parece muito confuso."
    show ramon stressed
    r "O quê? Ah... É você."
    g "Você tá machucado! Alguém fez isso com você?"
    show ramon disoriented
    r "Não é da sua conta."

    menu:
        extend " "

        "\"Você realmente precisa me tratar assim? Só tô tentando ajudar!\"":
            show ramon stressed
            r "Eu pedi sua ajuda por acaso?"
            show guilherme worried
            g "Você não precisa pedir pra eu te ajudar ou me preocupar com você!"
            $ sum_relationship("ramon", -5)

        "\"Ok, você está irritado. Entendi.\"":
            show ramon serious
            r "Obrigado pela compreensão."
            show guilherme worried
            g "Imagino que você não queira conversar, né?"
            r "Exato."
            $ sum_relationship("ramon", 5)

        "\"Calma, só tô tentando ajudar. Você parece estar passando mal.":
            show ramon stressed
            r "Eu já disse que tá tudo bem! Para de insistir!"

    narrador "Ele levantou com dificuldade."
    show guilherme worried
    g "{=pensamento}\"Isso não faz sentido... Ramón pode ser reservado, mas nunca imaginei que ele reagiria assim. Acho que ele não gosta de ser visto nessa situação. Será que aconteceu algo grave?"
    play sound sfx_CellphoneVibrating
    narrador "{=sussurro}*Vrrrrrr*"
    show ramon serious
    g "{=pensamento}\"Uma mensagem do Juliano...\""

    j_nvl "Guilherme, você soube do que aconteceu com um estudante?"
    j_nvl "Parece que a situação foi bem séria."
    call close_phone from _call_close_phone1
    g "{=pensamento}\"Primeiro o desaparecimento do veterano, agora Ramón aparece machucado. E Juliano parece saber de alguma coisa. Preciso descobrir o que tá acontecendo...\""

label main_route.scene_8:
    ## CENA 8:
    scene black with fade

    g "{=pensamento}\"Tenho algumas opções. Posso tentar conversar com Ramón de novo, procurar Juliano pra entender o que ele sabe ou ir ao treino com Diego e pedir a ajuda dele.\""
    g "{=pensamento}\"O que devo fazer?\""
    
    menu:
        extend " "
        "Encontrar Juliano e investigar as informações que ele recebeu":
            jump juliano_route.scene_8_1
        "Continuar com Ramón":
            jump ramon_route.scene_8_2
        "Ir ao treino de Diego e conversar com ele sobre Ramón":
            jump diego_route.scene_8_3

label main_route.scene_9:
    ## CENA 9:
    scene bg uneb_entrance with fade
    show guilherme worried at char_leftmost with dissolve

    g "{=pensamento}\"Nossa, ontem foi um dia complicado. Mas eu não posso ignorar o que aconteceu. Preciso investigar melhor o caso...\""
    g "{=pensamento}\"Primeiro, preciso confirmar os fatos. Descobrir onde Ramón esteve, com quem falou e se alguém viu alguma coisa...\""
    show guilherme serious
    g "{=pensamento}\"Também preciso entender se isso tem alguma relação com o desaparecimento do Jhonatas...\""
    g "{=pensamento}\"Se alguém tá por trás disso, uma hora vai cometer algum erro. E eu vou descobrir.\""

label main_route.scene_10:
    ## CENA 10:
    scene bg classroom with fade

    show guilherme:
        xalign 0.25
        xanchor 0.5
        zoom 0.55
        yalign 1.2
    show marcelo:
        xalign 0.75
        xanchor 0.5
        yalign 1.0
        zoom 0.6
    with dissolve

    marcelo "Meu povo! Pra próxima aula vocês vão desenhar a concept art de um toco no blender em 2D."
    marcelo "Não esqueçam de colocar no drive porque a gente vai usar ele na próxima aula pra modelar o nosso toco, beleza? Liberados!"

    show guilherme:
        parallel:
            ease 0.2 zoom 0.6
        parallel:
            ease 0.2 yalign 1.0

    g "Value, Professor Marcelo!"

label main_route.scene_11:
    ## CENA 11:
    scene bg school_corridor with fade

    show guilherme at char_leftmost with dissolve

    g "{=pensamento}\"Eu sou péssimo nas aulas de Arte, mas elas são divertidas…\""

    show juliano no_glasses_serious at char_rightmost with dissolve
    g "{=pensamento}\"Ah, o Juliano está bem ali. O que ele pode estar fazendo aqui?\""
    show guilherme serious
    g "{=pensamento}\"Hmmm, ele parece nervoso, está olhando para todos os lados.\""
    show guilherme smiling
    g "Juliano? Ei! Tá tudo bem?"
    show juliano no_glasses_scared
    narrador "Ele bloqueou a tela do celular rápido quando me viu chegando."
    j "Ah, Guilherme. Oi."
    show guilherme worried
    g "Você parece preocupado. Aconteceu alguma coisa?"
    show juliano no_glasses_serious
    j "Não é nada. Só umas mensagens idiotas."
    g "Mensagens? De quem?"
    narrador "Ele hesita um pouco. E depois de alguns segundos me mostra a tela do celular."
    g "Espera... tão ameaçando você?"
    j "É. Começou ontem à noite. Uma conta que eu nunca vi começou a mandar mensagens dizendo pra eu parar de falar sobre certas coisas."
    g "Certas coisas? Você sabe do que tão falando?"
    j "Acho que tem a ver com o que tenho investigado pro Jornal Universitário. Eu não falei nada demais, só repeti o que ouvi. Mas parece que alguém não gostou."
    narrador "Eu li algumas das mensagens. O perfil não possui foto, publicações ou informações que permitam identificar o responsável."
    show guilherme serious
    g "Você reconhece esse perfil?"
    j "Não. A conta é praticamente vazia. E, quando tentei responder, a pessoa apagou algumas mensagens e parou de falar comigo por um tempo."
    g "Você guardou as mensagens anteriores?"
    j "Algumas… Tirei print da tela antes que desaparecessem."
    show guilherme thoughtfull
    g "{=pensamento}\"Isso não parece uma simples brincadeira. Alguém quer impedir Juliano de falar. Mas o que exatamente ele sabe? E será que essa pessoa também tem alguma ligação com o que aconteceu com Ramón ou com o Jhonatas?\""
    show guilherme serious
    g "Juliano, precisamos tomar cuidado. Não apaga nada e não tenta confrontar essa pessoa sozinho."
    show juliano no_glasses_scared
    j "Eu sei. Mas, sinceramente, tô começando a ficar com medo."
    g "Vamos descobrir quem tá por trás disso. Só precisamos fazer as coisas direito."
    g "{=pensamento}\"O desaparecimento do Jhonatas, os ferimentos de Ramón e agora as ameaças contra Juliano...\""
    g "{=pensamento}\"Talvez tudo isso esteja conectado. E, se estiver, alguém tá fazendo de tudo pra que a verdade não venha à tona.\""

label main_route.scene_12:
    ## CENA 12: 
    ## CENÁRIO - 
    ## PERSONAGENS - Guilherme
    scene black with fade

    g "{=pensamento}\"A situação no campus está ficando fora de controle. Ramón foi atacado, Juliano está sendo ameaçado e há um veterano desaparecido. Preciso tomar uma atitude hoje mesmo. Por onde devo começar?\""
    menu:
        extend " "
        "Investigar as ameaças na rede social com Juliano.":
            jump juliano_route.scene_12_1
        "Investigar a cafeteria onde Ramón foi dopado.":
            jump ramon_route.scene_12_2
        "Pedir ajuda a Diego para investigar a quadra onde Jhonatas desapareceu.":
            jump diego_route.scene_12_3

label main_route.scene_13:
    ## CENA 13: 
    ## CENÁRIO - Rádio Universitária
    ## PERSONAGENS - Guilherme, Juliano
    show guilherme worried
    narrador "Me sinto nervoso, do tipo que fazem as minhas mãos suarem e meus pés agirem rápido em direção ao destino que preciso chegar."
    narrador "Juliano, como ele poderia ter agido assim? Como poderia ter sido tão frio a ponto de enganar pessoas e pior, machucá-las tão severamente?"
    narrador "Me sinto completamente impotente e enganado porque acima de tudo ele era meu amigo, ao menos eu pensava que era…"
    narrador "Não me prendo a isso, minha mão bate no botão com força fazendo com que a sala se tranque o microfone fique disponível.”"
    show guilherme angry
    g "Juliano! É a sua maldita hora de confessar o que você fez! O que vem feito todo esse tempo!"
    show juliano crazy_2
    narrador "A postura solar, alegre e acolhedora de Juliano se desmorona por completo em segundos..."
    narrador "Sua expressão fica entre o desespero e uma obsessão doentia, ele não parece não querer fugir ou me contrariar, ele apenas está com lágrimas quentes escorrendo pelo rosto enquanto ele dá uma risada histérica. Eu nunca tinha visto ele assim."
    show juliano hysterical_2
    j "{=grito}{cps=10}SIM!{/cps}{/=grito}{w=0.4} Fui eu! Fui eu que fiz tudo, Guilherme! O envenenamento na cafeteria, os boatos pelo campus, o sumiço daquele veterano nojento...{w=.8} {cps=10}{sc=3}{b}EU FIZ TUDO{/b}{/sc}{/cps} {cps=5}{sc=3}{b}POR{/b}{/sc}{/cps} {cps=3}{sc=3}{b}VOCÊ!{/b}{/sc}{/cps}"
    show guilherme scared
    narrador "Eu dei um passo pra trás, horrorizado com a reação dele."
    g "Você enlouqueceu de vez, Juliano?! Por que diabos você faria uma crueldade dessas?! E por mim? Qual o sentido dessa merda doentia?!"
    show juliano hysterical_1
    j "{cps=10}{sc=5}{b}Porque eu te amo!{/b}{/sc}{/cps}{w=0.6} Eu estou completamente apaixonado por você desde o primeiro segundo em que você pisou nesse campus, na matrícula!"
    show juliano hysterical_2
    j "Eu fiz de tudo pra ser o cara perfeito pra você! Mas você não parava de olhar pros outros..."
    show juliano hysterical_1
    j "Ficava dando atenção pro idiota do Diego, pro ranzinza do Ramón! Até aquele seu veterano Jhonathas que postava sobre você..."
    show juliano hysterical_2
    j "Isso me enlouquecia, me deixavam paranoico, enciumado e…"
    show juliano hysterical_1
    j "Eu só estava protegendo o nosso amor, Guilherme! Eu limpei o caminho pra gente ficar junto!"
    g "Isso não é amor, Juliano! Isso é loucura!"
    show juliano hysterical_1 at char_rightmost, smooth_invert_x
    $ renpy.pause(0.1, hard=True)
    show juliano hysterical_2
    j "Juliano começou a rir de forma muito estranha, um arrepio subiu pela minha espinha, ele me deu as costas e se apoiou na bancada ainda rindo…"
    $ lover = get_highest_relationship(exclude=["juliano"])
    narrador "Eu não consegui pensar em muita coisa, peguei meu celular e mandei uma mensagem para o {b}{color=[lover['color']]}[lover['name']]{/color}{/b} com minha localização em tempo real. Ele pode pedir ajuda…"
    j "Se você não ficar comigo...{w=0.4} Se você me rejeitar depois de tudo o que eu fiz...{w=0.4} {cps=15}{sc=5}{b}EU JURO QUE ACABO COM OS DOIS!{/b}{/sc}{/cps}{w=0.8} Ninguém mais vai ter você se não for {cps=2}eu...{/cps}"
    show guilherme serious
    g "{=pensamento}\"Preciso ganhar tempo...\""
    show guilherme questioning
    g "Juliano… Do que você está falando? Como assim acabar com eles?"
    show juliano no_glasses_stressed
    narrador "Ele parece se recompor um pouco."
    show juliano no_glasses_smiling at char_rightmost, smooth_uninvert_x
    j "Eu amo sua inocência, meu bem."
    j "Vou fazer o mesmo que fiz com o Jhonatas: sequestrar e fazer picadinho deles…"
    g "..."
    show juliano no_glasses_stressed
    j "Seu amiguinho Ramon escapou por pouco, acho que eu poderia ter colocado mais sonífero no café dele… Vacilei"
    show guilherme worried
    g "Mas por quê, Juliano? Você não precisava…"
    show juliano no_glasses_smiling
    j "Eu já te disse, amor. Eu amo você e vou acabar com quem entrar no nosso caminho."
    j "Aquele Jhonatas só fez alguns posts falando de você, e vi ele comentando de um calouro do curso de Jogos que achou gatinho… Eu nem dei a oportunidade dele se aproximar de você."
    j "Eu te observo desde o dia da matrícula, mas achei que não precisaria me preocupar muito com pessoas de fora do seu curso. Daí apareceram essas pestes!"
    g "Juliano... Eu..."

    if lover['name'] == "Diego":
        jump diego_route.scene_14_1
    else:
        jump ramon_route.scene_14_2