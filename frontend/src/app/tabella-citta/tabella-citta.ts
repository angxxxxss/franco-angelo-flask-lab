import { Component, computed, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { DatiService, Citta } from '../services/dati-service';

@Component({ selector: 'app-tabella-citta', imports: [FormsModule], templateUrl: './tabella-citta.html' })
export class TabellaCitta {
  private readonly service = inject(DatiService);
  readonly citta = signal<Citta[]>([]);
  readonly errore = signal<string | null>(null);
  readonly caricamento = signal(true);
  readonly filtro = signal('');
  readonly cittaFiltrate = computed(() => {
    const testo = this.filtro().trim().toLowerCase();
    return this.citta().filter(c => c.citta.toLowerCase().includes(testo) || c.regione.toLowerCase().includes(testo));
  });

  constructor() { this.carica(); }
  carica(): void {
    this.errore.set(null);
    this.caricamento.set(true);
    this.service.getCitta().subscribe({
      next: dati => { this.citta.set(dati); this.caricamento.set(false); },
      error: err => { this.errore.set('Errore nel caricamento: ' + err.message); this.caricamento.set(false); },
    });
  }
}
