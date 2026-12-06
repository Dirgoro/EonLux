# EonLux Legacy

**EonLux Legacy** é uma distribuição Linux customizada baseada em **Debian 13 (Trixie)** com ambiente **XFCE**, compilada com `live-build` e projetada para oferecer baixo consumo de recursos, interface coesa e utilitários próprios do sistema.

---

## Principais Características

* **Base e Ambiente:** Debian 13 (Trixie) com desktop XFCE e **Thunar** como gerenciador de arquivos padrão.
* **Interface e Experiência Visual:**
  * Barra superior transparente com menu iniciar no canto superior esquerdo e indicador de data/hora.
  * *Dockbar* flutuante em cápsula com atalhos rápidos, janela de tarefas e lançador de aplicativos por seções (*Launchpad*).
  * Botões de controle de janela ordenados da esquerda para a direita como **Minimizar**, **Maximizar** e **Fechar**.
  * Tema visual unificado para GRUB, Plymouth e sessões GTK 3 / XFCE.
* **Utilitários Exclusivos do Sistema:**
  * **Eonlux Care Center:** Monitoramento de recursos e dados do sistema (uso de memória RAM, espaço em disco e temperaturas).
  * **Eorlux Safe Guard:** Diagnóstico e apoio à manutenção preventiva do hardware.
  * **Eonlux Store:** Central de aplicativos e pacotes do sistema.
  * **Eonlux Shell:** Terminal do sistema.
  * **Eonlux Shell Web:** Versão com acesso web integrada.
* **Política de Pacotes na ISO Live:** Clientes de e-mail e o servidor **CUPS** não são incluídos na imagem *live* por padrão (drivers de impressora destinam-se à instalação em disco).

---

## Estrutura do Projeto (`live-build`)

* `live-build/config/hooks/live/`: Hooks executados no ambiente `chroot` durante a montagem do sistema de arquivos base e da interface:
  * `010-eonlux-core-services.hook.chroot` — Serviços essenciais do sistema.
  * `020-eonlux-visual-assets.hook.chroot` — Geração e aplicação de ativos visuais e tema do bootloader.
  * `025-eonlux-boot-plymouth.hook.chroot` — Configuração de inicialização com Plymouth.
  * `029-eonlux-shutdown-screen.hook.chroot` — Configuração da tela de desligamento.
  * `042-eonlux-grub-theme.hook.chroot` e `051-eonlux-bootloader-theme.hook.chroot` — Temas e configurações do GRUB.
  * `045-eonlux-plymouth.hook.chroot` e `046-eonlux-plymouth-shutdown.hook.chroot` — Temas de *splash* e encerramento.
  * `050-eonlux-final-ui-lock.hook.chroot` — Barra superior, *dockbar*, menu iniciar, *launchpad*, temas XFWM4/GTK 3 e scripts auxiliares.
  * `060-build-eonlux-desktop.hook.chroot` — Ajustes finais do XFCE, remoção de clientes de e-mail/CUPS na *live* e utilitários exclusivos.
* `live-build/config/hooks/normal/`: Hooks executados na etapa de montagem da imagem/binário (ex.: `028-eonlux-binary-bootloader-assets.hook.binary`).

---

## Validação e Compilação

O repositório utiliza **GitHub Actions** para validar a sintaxe dos scripts Shell (`bash -n` / `shellcheck`) e Python (`python3 -m py_compile`) antes de compilar a ISO Debian 13 (`amd64`) e publicar o artefato com seu respectivo `SHA256`.

### Testes em Máquina Virtual

Para testar e depurar a ISO gerada sem alterar o sistema principal, recomenda-se utilizar uma máquina virtual (como **Oracle VirtualBox**) com alocação moderada de CPU e RAM, verificando:

1. Inicialização do menu do GRUB e transição para o *splash* visual.
2. Carregamento da sessão XFCE, barra superior, *dockbar*, menu iniciar e *launchpad*.
3. Execução dos utilitários exclusivos (`Eonlux Care Center`, `Eorlux Safe Guard`, `Eonlux Store`, `Eonlux Shell` e `Eonlux Shell Web`) e abertura de pastas no **Thunar**.

---

## Repositório

* **GitHub:** `https://github.com/Dirgoro/eonLux-legacy`
