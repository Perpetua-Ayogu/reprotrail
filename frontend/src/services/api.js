import axios from 'axios';

export const apisignup = (formData) => {
    return axios.post('/api/signup', formData);
};

export const apilogin = (formData) => {
    return axios.post('/api/login', formData);
};

export const apilogout = () => {
    return axios.post('/api/logout');
};
export const apifetchIssues = () => {
    return axios.get('/api/issues');
};

export const apisubmitIssue = (formData) => {
    return axios.post('/api/issues', formData);
};

export const apiupdateIssue = (id, formData) => {
    return axios.put(`/api/issues/${id}`, formData);
};

export const apideleteIssue = (id) => {
    return axios.delete(`/api/issues/${id}`);
};