import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../environments/environment';

export interface ProfiloUtente {
  nome: string;
  ruolo: string;
  linguaggi: string[];
}

@Injectable({ providedIn: 'root' })
export class ProfiloService {
  private readonly http = inject(HttpClient);
  getProfilo(): Observable<ProfiloUtente> {
    return this.http.get<ProfiloUtente>(`${environment.apiUrl}/profilo`);
  }
  getSaluto(nome: string): Observable<{ messaggio: string }> {
    return this.http.get<{ messaggio: string }>(`${environment.apiUrl}/saluto/${encodeURIComponent(nome)}`);
  }
}
