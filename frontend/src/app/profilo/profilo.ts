import { Component, inject, signal } from '@angular/core';
import { ProfiloService, ProfiloUtente } from '../services/profilo-service';

@Component({ selector: 'app-profilo', templateUrl: './profilo.html' })
export class Profilo {
  private readonly service = inject(ProfiloService);
  readonly profilo = signal<ProfiloUtente | null>(null);
  readonly errore = signal<string | null>(null);
  readonly caricamento = signal(false);
  readonly saluto = signal('');

  constructor() { this.carica(); }

  carica(): void {
    this.errore.set(null);
    this.caricamento.set(true);
    this.service.getProfilo().subscribe({
      next: dati => { this.profilo.set(dati); this.caricamento.set(false); },
      error: err => { this.errore.set('Il server non risponde: ' + err.message); this.caricamento.set(false); },
    });
  }

  saluta(nome: string): void {
    if (!nome.trim()) return;
    this.errore.set(null);
    this.saluto.set('');
    this.service.getSaluto(nome.trim()).subscribe({
      next: risposta => this.saluto.set(risposta.messaggio),
      error: err => this.errore.set('Il server non risponde: ' + err.message),
    });
  }
}
