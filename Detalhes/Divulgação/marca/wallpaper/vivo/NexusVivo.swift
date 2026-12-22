// Papel de parede vivo do Nexus (macOS). Uma janela por tela, atrás dos ícones, que não recebe cliques.
// O fundo é a imagem parada; por cima, cada nó e cada ligação tem uma camada apagada que acende perto do cursor
// e passa a luz para os vizinhos. Sem movimento e sem luz, o relógio desacelera e nada é redesenhado.
// Só lê a posição do cursor (NSEvent.mouseLocation): não pede permissão, não lê teclado, não usa rede.
import AppKit

struct Cena: Decodable { let w: CGFloat, h: CGFloat; let nos: [[Item]]; let ligacoes: [[Int]] }
enum Item: Decodable {
    case n(Double), s(String)
    init(from d: Decoder) throws {
        let c = try d.singleValueContainer()
        if let v = try? c.decode(Double.self) { self = .n(v) } else { self = .s(try c.decode(String.self)) }
    }
    var num: CGFloat { if case .n(let v) = self { return CGFloat(v) }; return 0 }
    var txt: String { if case .s(let v) = self { return v }; return "" }
}
func cor(_ hex: Int, _ a: CGFloat = 1) -> CGColor {
    CGColor(srgbRed: CGFloat(hex >> 16 & 255) / 255, green: CGFloat(hex >> 8 & 255) / 255, blue: CGFloat(hex & 255) / 255, alpha: a)
}
struct Tema { let nome: String, no: Int, fio: Int, ouro: Int, miolo: Int
    static let escuro = Tema(nome: "escuro", no: 0xBFA6FA, fio: 0xCDBBFF, ouro: 0xF0CC74, miolo: 0xFFFFFF)
    static let claro = Tema(nome: "claro", no: 0x6F3BD0, fio: 0x6F3BD0, ouro: 0xC08A1E, miolo: 0x4A2299) }

func halo(_ hex: Int, _ miolo: Int) -> CGImage {
    let n = 96, c = CGContext(data: nil, width: n, height: n, bitsPerComponent: 8, bytesPerRow: 0,
        space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
    let g = CGGradient(colorsSpace: nil, colors: [cor(miolo), cor(hex, 0.95), cor(hex, 0.28), cor(hex, 0)] as CFArray, locations: [0, 0.13, 0.26, 1])!
    let m = CGPoint(x: n / 2, y: n / 2)
    c.drawRadialGradient(g, startCenter: m, startRadius: 0, endCenter: m, endRadius: CGFloat(n / 2), options: [])
    return c.makeImage()!
}

final class Ceu {
    let raiz = CALayer(), palco = CALayer()
    let W: CGFloat, H: CGFloat
    var p: [CGPoint] = [], tipo: [String] = [], viz: [[Int]] = []
    var e: [CGFloat], el: [CGFloat], cn: [CALayer] = [], cl: [CALayer] = [], lig: [(Int, Int)] = []
    var cursor: CGPoint?, suave: CGPoint?, tam: CGSize
    var ambiente = 0

    init(cena: Cena, fundo: CGImage, tema: Tema, tam: CGSize) {
        W = cena.w; H = cena.h; self.tam = tam
        e = Array(repeating: 0, count: cena.nos.count); el = Array(repeating: 0, count: cena.ligacoes.count)
        raiz.frame = CGRect(origin: .zero, size: tam); raiz.masksToBounds = true
        palco.bounds = CGRect(x: 0, y: 0, width: W, height: H); palco.position = CGPoint(x: tam.width / 2, y: tam.height / 2)
        let s = escala; palco.setAffineTransform(CGAffineTransform(scaleX: s, y: s))
        palco.contents = fundo; raiz.addSublayer(palco)
        // y da cena cresce para baixo; o da camada, para cima
        for n in cena.nos { p.append(CGPoint(x: n[0].num, y: H - n[1].num)); tipo.append(n[4].txt) }
        viz = Array(repeating: [], count: p.count)
        for l in cena.ligacoes {
            let (a, b) = (l[0], l[1]); lig.append((a, b)); viz[a].append(b); viz[b].append(a)
            let c = CALayer(), d = hypot(p[b].x - p[a].x, p[b].y - p[a].y), forte = tipo[a] == "c"
            c.bounds = CGRect(x: 0, y: 0, width: d, height: forte ? 3.4 : 1.3)
            c.position = CGPoint(x: (p[a].x + p[b].x) / 2, y: (p[a].y + p[b].y) / 2)
            c.setAffineTransform(CGAffineTransform(rotationAngle: atan2(p[b].y - p[a].y, p[b].x - p[a].x)))
            c.backgroundColor = cor(forte ? tema.miolo : tema.fio); c.opacity = 0; c.allowsEdgeAntialiasing = true
            palco.addSublayer(c); cl.append(c)
        }
        let hn = halo(tema.no, tema.miolo), ho = halo(tema.ouro, tema.miolo)
        for (i, n) in cena.nos.enumerated() {
            let c = CALayer(), r = n[2].num, t = tipo[i] == "c" ? r * 7 : 11 + r * 9
            c.bounds = CGRect(x: 0, y: 0, width: t, height: t); c.position = p[i]
            c.contents = n[3].num > 0 ? ho : hn; c.opacity = 0
            palco.addSublayer(c); cn.append(c)
        }
    }
    var escala: CGFloat { max(tam.width / W, tam.height / H) }
    /// posição do cursor em coordenadas da tela (origem embaixo, à esquerda); nil = fora desta tela
    func apontar(_ q: CGPoint?) {
        guard let q = q else { cursor = nil; suave = nil; return }
        cursor = CGPoint(x: (q.x - tam.width / 2) / escala + W / 2, y: (q.y - tam.height / 2) / escala + H / 2)
        if suave == nil { suave = cursor }
    }
    /// avança 1/30 s; devolve true enquanto houver luz ou movimento
    func passo(mexeu: Bool) -> Bool {
        var alvo = [CGFloat](repeating: 0, count: p.count)
        if let c = cursor, var s = suave {
            s.x += (c.x - s.x) * 0.28; s.y += (c.y - s.y) * 0.28; suave = s
            if mexeu || hypot(c.x - s.x, c.y - s.y) > 1 {
                let R: CGFloat = 170
                for i in p.indices { let d = hypot(p[i].x - s.x, p[i].y - s.y); if d < R { let k = 1 - d / R; alvo[i] = min(1, k * 1.5) } }
            }
        }
        // a luz corre pelas ligações, enfraquecendo a cada nó
        for (a, b) in lig {
            if e[a] > 0.12 { alvo[b] = max(alvo[b], e[a] * 0.8) }
            if e[b] > 0.12 { alvo[a] = max(alvo[a], e[b] * 0.8) }
        }
        var vivo = false
        CATransaction.begin(); CATransaction.setDisableActions(true)
        for i in e.indices {
            let v = alvo[i] > e[i] ? e[i] + (alvo[i] - e[i]) * 0.16 : e[i] * 0.972
            let novo = v < 0.012 ? 0 : v
            if novo != e[i] { e[i] = novo; cn[i].opacity = Float(novo) }
            if novo > 0 { vivo = true }
        }
        for (i, l) in lig.enumerated() {
            let v = min(1, sqrt(e[l.0] * e[l.1])) * 0.85
            if abs(v - el[i]) > 0.002 || (v == 0 && el[i] != 0) { el[i] = v; cl[i].opacity = Float(v) }
        }
        CATransaction.commit()
        return vivo
    }
    /// de tempos em tempos uma constelação acende sozinha
    func cintilar() { if let i = p.indices.filter({ tipo[$0] == "g" && !viz[$0].isEmpty }).randomElement() { e[i] = 0.75 } }
}

func recurso(_ n: String) -> URL { Bundle.main.resourceURL!.appendingPathComponent(n) }
func imagem(_ u: URL) -> CGImage { CGImageSourceCreateImageAtIndex(CGImageSourceCreateWithURL(u as CFURL, nil)!, 0, nil)! }

final class App: NSObject, NSApplicationDelegate {
    let cena = try! JSONDecoder().decode(Cena.self, from: Data(contentsOf: recurso("cena.json")))
    var telas: [(NSWindow, Ceu, NSScreen)] = [], relogio: Timer?, ultimo = CGPoint.zero, rapido = false, pausado = false
    var proximo = Date().addingTimeInterval(4), item: NSStatusItem!
    var tema: Tema { UserDefaults.standard.string(forKey: "tema") == "claro" ? .claro : .escuro }

    func applicationDidFinishLaunching(_ n: Notification) {
        item = NSStatusBar.system.statusItem(withLength: NSStatusItem.squareLength)
        item.button?.image = NSImage(systemSymbolName: "sparkles", accessibilityDescription: "Nexus: papel de parede vivo")
        let m = NSMenu()
        for (t, a) in [("Pausar", #selector(pausar)), ("Trocar claro/escuro", #selector(trocar)), ("Sair", #selector(sair))] {
            m.addItem(withTitle: t, action: a, keyEquivalent: "").target = self }
        item.menu = m
        montar()
        NotificationCenter.default.addObserver(self, selector: #selector(montar), name: NSApplication.didChangeScreenParametersNotification, object: nil)
        marcar(false)
    }
    @objc func montar() {
        telas.forEach { $0.0.orderOut(nil) }; telas = []
        let f = imagem(recurso("fundo-\(tema.nome).png"))
        for s in NSScreen.screens {
            let w = NSWindow(contentRect: s.frame, styleMask: .borderless, backing: .buffered, defer: false)
            w.isReleasedWhenClosed = false
            w.level = NSWindow.Level(rawValue: Int(CGWindowLevelForKey(.desktopWindow)))
            w.collectionBehavior = [.canJoinAllSpaces, .stationary, .ignoresCycle]
            w.ignoresMouseEvents = true; w.hasShadow = false; w.isOpaque = true; w.backgroundColor = .black
            let c = Ceu(cena: cena, fundo: f, tema: tema, tam: s.frame.size), v = NSView(frame: CGRect(origin: .zero, size: s.frame.size))
            c.palco.contentsScale = s.backingScaleFactor
            v.layer = CALayer(); v.wantsLayer = true; v.layer!.addSublayer(c.raiz)
            w.contentView = v; w.setFrame(s.frame, display: true); w.orderFront(nil)
            telas.append((w, c, s))
        }
    }
    func marcar(_ r: Bool) {
        rapido = r; relogio?.invalidate()
        relogio = Timer.scheduledTimer(withTimeInterval: r ? 1.0 / 30 : 0.15, repeats: true) { [weak self] _ in self?.bater() }
        relogio!.tolerance = r ? 0.004 : 0.05
    }
    /// --passeio: cursor simulado em círculo, que anima até com a tela coberta, para medir o consumo sem mexer no cursor real
    var passeio: CGPoint? {
        guard CommandLine.arguments.contains("--passeio"), let f = NSScreen.main?.frame else { return nil }
        let t = Date().timeIntervalSinceReferenceDate
        return CGPoint(x: f.midX + cos(t) * f.width * 0.4, y: f.midY + sin(t) * f.height * 0.35)
    }
    func bater() {
        let q = passeio ?? NSEvent.mouseLocation, mexeu = hypot(q.x - ultimo.x, q.y - ultimo.y) > 0.5; ultimo = q
        let cint = Date() > proximo && !ProcessInfo.processInfo.isLowPowerModeEnabled
        if cint { proximo = Date().addingTimeInterval(.random(in: 5...10)) }
        var vivo = false
        for (w, c, s) in telas where w.occlusionState.contains(.visible) || passeio != nil {
            c.apontar(s.frame.contains(q) ? CGPoint(x: q.x - s.frame.minX, y: q.y - s.frame.minY) : nil)
            if cint { c.cintilar() }
            if c.passo(mexeu: mexeu) { vivo = true }
        }
        if vivo != rapido { marcar(vivo) }
        if passeio != nil, Int.random(in: 0..<60) == 0 { print("visíveis:", telas.filter { $0.0.occlusionState.contains(.visible) }.count, "rápido:", rapido); fflush(stdout) }
    }
    @objc func pausar(_ i: NSMenuItem) {
        pausado.toggle(); i.title = pausado ? "Continuar" : "Pausar"
        if pausado { relogio?.invalidate(); montar() } else { marcar(false) }
    }
    @objc func trocar() { UserDefaults.standard.set(tema.nome == "claro" ? "escuro" : "claro", forKey: "tema"); montar() }
    @objc func sair() { NSApp.terminate(nil) }
}

// --quadros <pasta> <tema>: grava quadros de um passeio do cursor, para conferir sem abrir janela
let args = CommandLine.arguments
if args.count >= 4, args[1] == "--quadros" {
    let t: Tema = args[3] == "claro" ? .claro : .escuro, tam = CGSize(width: 1280, height: 800)
    let c = Ceu(cena: try! JSONDecoder().decode(Cena.self, from: Data(contentsOf: recurso("cena.json"))), fundo: imagem(recurso("fundo-\(t.nome).png")), tema: t, tam: tam)
    let via = [CGPoint(x: 1240, y: 690), CGPoint(x: 1000, y: 560), CGPoint(x: 880, y: 250), CGPoint(x: 500, y: 420), CGPoint(x: 180, y: 520), CGPoint(x: 300, y: 740)]
    for q in 0..<240 {
        let f = min(CGFloat(q) / 180, 0.9999) * CGFloat(via.count - 1), k = Int(f), u = f - CGFloat(k)
        c.apontar(CGPoint(x: via[k].x + (via[k + 1].x - via[k].x) * u, y: via[k].y + (via[k + 1].y - via[k].y) * u))
        _ = c.passo(mexeu: q < 180)
        guard q % 3 == 0 else { continue }
        let g = CGContext(data: nil, width: 1280, height: 800, bitsPerComponent: 8, bytesPerRow: 0, space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
        c.raiz.render(in: g)
        let d = CGImageDestinationCreateWithURL(URL(fileURLWithPath: args[2] + String(format: "/%03d.png", q / 3)) as CFURL, "public.png" as CFString, 1, nil)!
        CGImageDestinationAddImage(d, g.makeImage()!, nil); CGImageDestinationFinalize(d)
    }
    exit(0)
}
let app = NSApplication.shared, del = App()
app.delegate = del; app.setActivationPolicy(.accessory); app.run()
