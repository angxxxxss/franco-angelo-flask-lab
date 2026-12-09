import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { MediaService, RisultatoMedia } from '../services/media-service';

@Component({ selector: 'app-media', imports: [FormsModule], templateUrl: './media.html' })
export class Media {
  private readonly service = inject(MediaService);
  readonly testo = signal('7, 8, 6.5');
  readonly risultato = signal<RisultatoMedia | null>(null);
  readonly errore = signal<string | null>(null);
  readonly caricamento = signal(false);

  calcola(): void {
    this.risultato.set(null);
    this.errore.set(null);
    // Number('') vale 0: gli elementi vuoti diventano null, così il backend li rifiuta.
    const voti = this.testo().trim() === '' ? [] : this.testo().split(',').map(parte => {
      const numero = Number(parte.trim());
      return parte.trim() !== '' && Number.isFinite(numero) ? numero : null;
    });
    this.caricamento.set(true);
    this.service.calcola(voti).subscribe({
      next: dati => { this.risultato.set(dati); this.caricamento.set(false); },
      error: err => {
        this.errore.set(err.error?.errore ?? 'Il server non risponde: ' + err.message);
        this.caricamento.set(false);
      },
    });
  }
}
